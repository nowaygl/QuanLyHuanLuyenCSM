import os
import sys
import webview


def resource_path(rel_path):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel_path)


class DesktopApi:
    def __init__(self):
        self._window = None

    def set_window(self, win):
        self._window = win

    def save_file(self, content, filename):
        try:
            if not self._window:
                return {'ok': False}
            ext = os.path.splitext(filename)[1].lower()
            if ext == '.doc':
                ftypes = ('Word Document (*.doc)', 'All files (*.*)')
            elif ext == '.json':
                ftypes = ('JSON Data (*.json)', 'All files (*.*)')
            elif ext == '.csv':
                ftypes = ('CSV Excel (*.csv)', 'All files (*.*)')
            else:
                ftypes = ('All files (*.*)',)
            res = self._window.create_file_dialog(
                webview.SAVE_DIALOG,
                save_filename=filename,
                file_types=ftypes,
            )
            if not res:
                return {'ok': False}
            target = res[0] if isinstance(res, (list, tuple)) else res
            with open(target, 'w', encoding='utf-8') as f:
                f.write(content)
            return {'ok': True, 'path': target}
        except Exception as e:
            return {'ok': False, 'error': str(e)}


if __name__ == '__main__':
    html_file = resource_path(os.path.join('web', 'index.html'))
    if not os.path.exists(html_file):
        html_file = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'web', 'index.html'))

    api = DesktopApi()
    win = webview.create_window(
        'QUẢN LÝ CHẤT LƯỢNG HUẤN LUYỆN CHIẾN SĨ MỚI',
        url=html_file,
        js_api=api,
        width=1280,
        height=820,
        min_size=(900, 620),
    )
    api.set_window(win)
    webview.start(http_server=True, http_port=18960, private_mode=False)
