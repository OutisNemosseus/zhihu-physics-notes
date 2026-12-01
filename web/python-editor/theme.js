import * as monaco from 'monaco-editor/editor/editor.api';

monaco.editor.defineTheme('tong-dark', {
  base: 'vs-dark', inherit: true,
  rules: [
    { token: '', foreground: 'D4D4D4' },
    { token: 'keyword', foreground: 'C586C0' },
    { token: 'string', foreground: 'CE9178' },
    { token: 'number', foreground: 'B5CEA8' },
    { token: 'comment', foreground: '7FA665' },
    { token: 'variable', foreground: '9CDCFE' },
    { token: 'parameter', foreground: '9CDCFE' },
    { token: 'selfParameter', foreground: '9CDCFE' },
    { token: 'clsParameter', foreground: '9CDCFE' },
    { token: 'property', foreground: '9CDCFE' },
    { token: 'function', foreground: 'DCDCAA' },
    { token: 'method', foreground: 'DCDCAA' },
    { token: 'class', foreground: '4EC9B0' },
    { token: 'type', foreground: '4EC9B0' },
    { token: 'typeParameter', foreground: '4EC9B0' },
    { token: 'namespace', foreground: '4EC9B0' },
    { token: 'decorator', foreground: 'DCDCAA' },
    { token: 'variable.readonly', foreground: '4FC1FF' },
    { token: 'enumMember', foreground: '4FC1FF' },
  ],
  colors: { 'editor.background': '#1e1e1e', 'editor.foreground': '#d4d4d4', 'editorLineNumber.foreground': '#858585', 'editorLineNumber.activeForeground': '#eeeeee', 'editor.selectionBackground': '#264f78' },
});
