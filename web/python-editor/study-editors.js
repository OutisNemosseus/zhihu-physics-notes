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
async function startColors() {
  await service.start('');
  monaco.languages.registerDocumentSemanticTokensProvider('python', {
    getLegend: () => service.legend,
    provideDocumentSemanticTokens(model, _, cancel) {
      const version = model.getVersionId();
      const current = () => !cancel.isCancellationRequested && !model.isDisposed() && model.getVersionId() === version;
      const result = queue.then(async () => {
        if (!current()) return null;
        service.change(model.getValue());
        const tokens = await service.tokens();
        return current() && tokens ? {data: new Uint32Array(tokens.data)} : null;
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
    const source = draft ? target.value : target.querySelector('code').textContent;
    const host = document.createElement('div');
    host.className = 'study-editor';
    host.style.height = (draft ? 330 : Math.min(500, source.trimEnd().split('\n').length * 21 + 24)) + 'px';
    target.after(host);
    try {
      const editor = monaco.editor.create(host, {
        value: source, language: 'python', theme: 'tong-dark',
        ariaLabel: draft ? target.getAttribute('aria-label') : 'Python 参考代码',
        readOnly: !draft, domReadOnly: !draft, automaticLayout: true,
        minimap: {enabled: false}, scrollBeyondLastLine: false,
        scrollbar: {alwaysConsumeMouseWheel: false}, lineNumbersMinChars: 3,
        fontSize: 14, lineHeight: 21, padding: {top: 8, bottom: 8},
        'semanticHighlighting.enabled': true,
      });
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
document.querySelectorAll('.codebox > pre, textarea[data-draft]').forEach(el => observer.observe(el));
