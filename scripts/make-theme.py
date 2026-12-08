# "ZARSX Mirror" VS Code theme (owner 2026-12-08): his active "Dark 2026" with the iPhone Liquid Glass look - frosted navy glass panels,
# light glass edges, cyan glass glow on focus and on the active tab, glass pop-ups. Syntax colours stay exactly as in Dark 2026.
import json, os, sys, zipfile, io

src = json.load(open('' + __import__('os').path.join(__import__('os').path.dirname(__file__), 'dark2026-colors.json') + ''))
colors = dict(src['colorMap'])

EDGE = '#ffffff1f'     # the bright glass edge
EDGE2 = '#ffffff12'
GLOW = '#7dd3fc'       # cyan glass light
G = {
    # surfaces: deep navy glass, each layer a little lighter (frosted)
    'editor.background': '#0d1220', 'editorGutter.background': '#0d1220', 'minimap.background': '#0d1220e6',
    'sideBar.background': '#111a2c', 'sideBarSectionHeader.background': '#ffffff08', 'sideBarSectionHeader.border': EDGE2, 'sideBar.border': EDGE2,
    'activityBar.background': '#0f1727', 'activityBar.border': EDGE2, 'activityBar.activeBorder': GLOW, 'activityBar.activeBackground': '#ffffff0d',
    'activityBar.foreground': '#e6f4ff', 'activityBar.inactiveForeground': '#8a98b8', 'activityBarBadge.background': GLOW, 'activityBarBadge.foreground': '#06121f',
    'titleBar.activeBackground': '#0f1727', 'titleBar.inactiveBackground': '#0d1422', 'titleBar.border': EDGE2, 'titleBar.activeForeground': '#dbe7ff',
    'statusBar.background': '#0f1727', 'statusBar.border': EDGE2, 'statusBar.foreground': '#b9c6e4', 'statusBar.noFolderBackground': '#0f1727',
    'statusBarItem.hoverBackground': '#ffffff14', 'statusBarItem.remoteBackground': '#2563eb', 'statusBar.debuggingBackground': '#7c3aed',
    'panel.background': '#0f1727', 'panel.border': EDGE, 'panelTitle.activeBorder': GLOW, 'panelTitle.activeForeground': '#e6f4ff',
    'editorGroupHeader.tabsBackground': '#0f1727', 'editorGroupHeader.tabsBorder': EDGE2, 'editorGroup.border': EDGE2,
    'tab.activeBackground': '#16213a', 'tab.activeBorderTop': GLOW, 'tab.activeBorder': '#16213a', 'tab.activeForeground': '#f2f7ff',
    'tab.inactiveBackground': '#0f1727', 'tab.inactiveForeground': '#8d9bbb', 'tab.hoverBackground': '#ffffff0d', 'tab.border': EDGE2,
    'tab.unfocusedActiveBorderTop': '#7dd3fc66', 'breadcrumb.background': '#0d1220',
    # glass pop-ups: frosted, lit edge, deep shadow
    'editorWidget.background': '#16203aee', 'editorWidget.border': EDGE, 'editorHoverWidget.background': '#16203af2', 'editorHoverWidget.border': EDGE,
    'editorSuggestWidget.background': '#16203af2', 'editorSuggestWidget.border': EDGE, 'editorSuggestWidget.selectedBackground': '#7dd3fc26',
    'quickInput.background': '#16203af5', 'quickInputTitle.background': '#ffffff0a', 'widget.border': EDGE, 'widget.shadow': '#000000a6',
    'menu.background': '#16203af5', 'menu.border': EDGE, 'menu.selectionBackground': '#7dd3fc2e', 'menu.separatorBackground': EDGE2,
    'notifications.background': '#16203af5', 'notifications.border': EDGE, 'notificationCenterHeader.background': '#1b2744',
    'peekViewEditor.background': '#111a2e', 'peekViewResult.background': '#16203a', 'peekViewTitle.background': '#1b2744', 'peekView.border': GLOW,
    'debugToolBar.background': '#16203af0', 'commandCenter.background': '#ffffff0d', 'commandCenter.border': EDGE, 'commandCenter.activeBackground': '#ffffff17',
    # glass inputs and buttons
    'input.background': '#ffffff0a', 'input.border': EDGE, 'inputOption.activeBorder': GLOW, 'inputOption.activeBackground': '#7dd3fc26',
    'dropdown.background': '#16203a', 'dropdown.border': EDGE, 'checkbox.background': '#ffffff0d', 'checkbox.border': EDGE,
    'button.background': '#2f7cf6', 'button.hoverBackground': '#4b91ff', 'button.foreground': '#ffffff', 'button.border': '#ffffff2e',
    'button.secondaryBackground': '#ffffff14', 'button.secondaryHoverBackground': '#ffffff21', 'button.secondaryForeground': '#e6eeff',
    'badge.background': '#7dd3fc33', 'badge.foreground': '#e0f2fe',
    # light, focus and selection
    'focusBorder': '#7dd3fc99', 'contrastActiveBorder': None, 'selection.background': '#7dd3fc40',
    'list.activeSelectionBackground': '#7dd3fc24', 'list.activeSelectionForeground': '#f2f9ff', 'list.inactiveSelectionBackground': '#ffffff12',
    'list.hoverBackground': '#ffffff0b', 'list.focusOutline': '#7dd3fc80', 'list.highlightForeground': GLOW, 'tree.indentGuidesStroke': '#ffffff1a',
    'editor.lineHighlightBackground': '#ffffff07', 'editor.lineHighlightBorder': '#ffffff0d', 'editorCursor.foreground': GLOW,
    'editor.selectionBackground': '#3b82f659', 'editor.inactiveSelectionBackground': '#3b82f626', 'editor.selectionHighlightBackground': '#7dd3fc1f',
    'editor.findMatchBackground': '#f59e0b66', 'editor.findMatchHighlightBackground': '#7dd3fc2e', 'editor.wordHighlightBackground': '#ffffff12',
    'editorLineNumber.foreground': '#4b5878', 'editorLineNumber.activeForeground': '#cfe3ff', 'editorIndentGuide.background1': '#ffffff0d',
    'editorIndentGuide.activeBackground1': '#7dd3fc55', 'editorBracketMatch.background': '#7dd3fc1f', 'editorBracketMatch.border': '#7dd3fc80',
    'scrollbarSlider.background': '#ffffff1a', 'scrollbarSlider.hoverBackground': '#ffffff2b', 'scrollbarSlider.activeBackground': '#7dd3fc55', 'scrollbar.shadow': '#00000080',
    'sash.hoverBorder': GLOW, 'progressBar.background': GLOW, 'textLink.foreground': GLOW, 'textLink.activeForeground': '#bae6fd',
    'terminal.background': '#0d1220', 'terminalCursor.foreground': GLOW, 'terminal.border': EDGE2,
    'gitDecoration.addedResourceForeground': '#6ee7b7', 'gitDecoration.modifiedResourceForeground': '#93c5fd', 'gitDecoration.untrackedResourceForeground': '#86efac',
    'editorOverviewRuler.border': '#ffffff0d', 'welcomePage.tileBackground': '#16203a', 'welcomePage.tileBorder': EDGE,
    'keybindingLabel.background': '#ffffff12', 'keybindingLabel.border': EDGE, 'keybindingLabel.bottomBorder': '#ffffff2e',
    'chat.requestBackground': '#ffffff08', 'chat.slashCommandBackground': '#7dd3fc26', 'chat.requestBorder': EDGE2,
}
for k, v in G.items():
    if v is None:
        colors.pop(k, None)
    else:
        colors[k] = v

theme = {
    '$schema': 'vscode://schemas/color-theme', 'name': 'ZARSX Mirror', 'type': 'dark', 'semanticHighlighting': True,
    'colors': dict(sorted(colors.items())), 'tokenColors': src['themeTokenColors'],
}
# the Dark 2026 semantic colours, as theme rules
sem = {}
for r in src.get('semanticTokenRules') or []:
    st = r.get('_style') or {}
    rule = {}
    if st.get('_foreground'): rule['foreground'] = st['_foreground']
    for f in ('bold', 'italic', 'underline', 'strikethrough'):
        if st.get('_' + f) is not None: rule[f] = st['_' + f]
    if rule and r.get('_selector'): sem[r['_selector']] = rule if len(rule) > 1 else rule.get('foreground', rule)
if sem:
    theme['semanticTokenColors'] = sem

pkg = {
    'name': 'zarsx-mirror-theme', 'displayName': 'ZARSX Mirror Theme', 'description': 'Dark 2026 with the iPhone Liquid Glass look - frosted glass panels, lit glass edges, cyan glass glow.',
    'version': '1.0.0', 'publisher': 'zarsx', 'engines': {'vscode': '^1.80.0'}, 'categories': ['Themes'],
    'contributes': {'themes': [{'label': 'ZARSX Mirror', 'uiTheme': 'vs-dark', 'path': './themes/zarsx-mirror-color-theme.json'}]},
}
manifest = f'''<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="zarsx-mirror-theme" Version="1.0.0" Publisher="zarsx" />
    <DisplayName>ZARSX Mirror Theme</DisplayName>
    <Description xml:space="preserve">{pkg['description']}</Description>
    <Categories>Themes</Categories>
    <Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="^1.80.0" /></Properties>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
  <Dependencies/>
  <Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" /></Assets>
</PackageManifest>'''
types = '''<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension=".json" ContentType="application/json"/><Default Extension=".vsixmanifest" ContentType="text/xml"/></Types>'''
out = sys.argv[1]
os.makedirs(os.path.dirname(out), exist_ok=True)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('extension.vsixmanifest', manifest)
    z.writestr('[Content_Types].xml', types)
    z.writestr('extension/package.json', json.dumps(pkg, indent=2))
    z.writestr('extension/themes/zarsx-mirror-color-theme.json', json.dumps(theme, indent=2))
print('colors', len(colors), 'tokens', len(theme['tokenColors']), 'semantic', len(sem))
