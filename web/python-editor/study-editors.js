import * as monaco from 'monaco-editor/editor/editor.api';
import 'monaco-editor/languages/definitions/python/register';
import 'monaco-editor/editor/contrib/semanticTokens/browser/documentSemanticTokens';
import EditorWorker from 'monaco-editor/editor/editor.worker?worker';
import { PythonLanguageService } from './lsp.js';
import './theme.js';

self.MonacoEnvironment = { getWorker: () => new EditorWorker() };

// Serialize requests because the shared analyzer owns one active Python document.
const service = new PythonLanguageService(new URL('../basedpyright/pyright.worker.js', import.meta.url));
let queue = Promise.resolve();
const contexts = new WeakMap();

// Keep the analyzer's full-file scope for imports, local names and indented blocks.
function comparisonTokens(data, first, count) {
  const visible = [];
  let line = 0;
  let previous = first;
  let column = 0;
  for (let i = 0; i < data.length; i += 5) {
    line += data[i];
    column = data[i] ? data[i + 1] : column + data[i + 1];
    if (line >= first + count) break;
    if (line < first) continue;
    visible.push(line - previous, visible.length && line === previous ? data[i + 1] : column,
      data[i + 2], data[i + 3], data[i + 4]);
    previous = line;
  }
  return new Uint32Array(visible);
}
async function startColors() {
  await service.start('');
  monaco.languages.registerDocumentSemanticTokensProvider('python', {
    getLegend: () => service.legend,
    provideDocumentSemanticTokens(model, _, cancel) {
      const version = model.getVersionId();
      const current = () => !cancel.isCancellationRequested && !model.isDisposed() && model.getVersionId() === version;
      const result = queue.then(async () => {
        if (!current()) return null;
        const context = contexts.get(model);
        service.change(context ? context.file : model.getValue());
        const tokens = await service.tokens();
        if (!current() || !tokens) return null;
        return {data: context ? comparisonTokens(tokens.data, context.first, model.getLineCount()) : new Uint32Array(tokens.data)};
      });
      queue = result.catch(console.error);
      return result;
    },
    releaseDocumentSemanticTokens() {},
  });
}
let colors;
const observer = new IntersectionObserver(entries => {
  for (const {target, isIntersecting} of entries) {
    if (!isIntersecting) continue;
    observer.unobserve(target);
    const draft = target.matches('textarea');
    const compare = target.hasAttribute('data-source-start');
    const lines = compare ? [...target.querySelectorAll('.line code')].map(el => el.textContent) : [];
    const source = compare ? lines.join('\n') : draft ? target.value : target.querySelector('code').textContent;
    const first = compare ? Number(target.dataset.sourceStart) - 1 : 0;
    const host = document.createElement('div');
    host.className = 'study-editor';
    host.style.height = (draft ? 330 : Math.min(500, source.trimEnd().split('\n').length * 21 + 24)) + 'px';
    target.after(host);
    try {
      const editor = monaco.editor.create(host, {
        value: source, language: 'python', theme: 'tong-dark',
        lineNumbers: compare ? n => String(n + first) : 'on',
        ariaLabel: compare ? target.getAttribute('aria-label') : draft ? target.getAttribute('aria-label') : 'Python 参考代码',
        readOnly: !draft, domReadOnly: !draft, automaticLayout: true,
        minimap: {enabled: false}, scrollBeyondLastLine: false,
        scrollbar: {alwaysConsumeMouseWheel: false}, lineNumbersMinChars: 3,
        fontSize: 14, lineHeight: 21, padding: {top: 8, bottom: 8},
        'semanticHighlighting.enabled': true,
      });
      if (compare) {
        const selector = '[data-side="' + target.dataset.side + '"] .line code';
        const article = target.closest('article');
        const file = article.querySelector('template[data-full-source]')?.content.textContent ?? [...article.querySelectorAll(selector)].map(el => el.textContent).join('\n');
        contexts.set(editor.getModel(), {file, first});
        const decorations = [];
        target.querySelectorAll('.line').forEach((line, index) => {
          if (line.classList.contains('changed')) decorations.push({
            range: new monaco.Range(index + 1, 1, index + 1, 1),
            options: {isWholeLine: true, className: 'compare-' + target.dataset.side}
          });
        });
        editor.createDecorationsCollection(decorations);
      }
      if (draft) editor.onDidChangeModelContent(() => {
        target.value = editor.getValue();
        target.dispatchEvent(new Event('input'));
      });
      target.classList.add('monaco-ready');
      colors ??= startColors().catch(console.error);
    } catch (error) {
      host.remove();
      console.error(error);
    }
  }
}, {rootMargin: '200px'});
document.querySelectorAll('.codebox > pre, textarea[data-draft], [data-source-start]').forEach(el => observer.observe(el));
