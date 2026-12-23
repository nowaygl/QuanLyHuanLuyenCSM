import os
import sys
import webview

def resource_path(rel_path):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel_path)

if __name__ == '__main__':
    html_file = resource_path(os.path.join('web', 'index.html'))
    if not os.path.exists(html_file):
        html_file = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'web', 'index.html'))
    webview.create_window(
        'QUẢN LÝ CHẤT LƯỢNG HUẤN LUYỆN CHIẾN SĨ MỚI',
        url='file://' + html_file.replace('\\', '/'),
        width=1280,
        height=820,
        min_size=(900, 620)
    )
    webview.start(private_mode=False)
