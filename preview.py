# -*- coding: utf-8 -*-
"""本地预览服务器：让手机微信在局域网里直接打开动画，部署前先真机测试。"""
import os
import socket
import sys
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

try:  # 防止个别控制台编码问题
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
PORTS = [8899, 8898, 8897, 8896, 8895]


def lan_ip():
    """取本机局域网 IP（不发任何数据，只探测路由）。"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("223.5.5.5", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "127.0.0.1"


def main():
    os.chdir(ROOT)
    srv, port = None, None
    for p in PORTS:
        try:
            srv = ThreadingHTTPServer(("0.0.0.0", p), SimpleHTTPRequestHandler)
            port = p
            break
        except OSError:
            continue
    if srv is None:
        print("8895~8899 端口都被占用了，请关闭相关程序后重试。")
        input("按回车键退出...")
        return

    ip = lan_ip()
    url_pc = "http://127.0.0.1:%d/index.html" % port
    url_phone = "http://%s:%d/index.html" % (ip, port)

    print("")
    print("  折一架小风车 - 本地预览服务已启动（请保持本窗口开着）")
    print("  ----------------------------------------------------")
    print("")
    print("  电脑上预览:  " + url_pc)
    print("  手机上预览:  " + url_phone)
    print("")
    print("  手机真机测试（微信环境）:")
    print("   1. 确保手机和这台电脑连的是同一个 Wi-Fi")
    print("   2. 打开微信，把上面的「手机上预览」网址发给「文件传输助手」")
    print("   3. 在聊天里点开这个链接，就能在微信内置浏览器里看到动画")
    print("   4. 测试完按 Ctrl+C 或直接关闭本窗口即可停止")
    print("")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("")
        print("预览服务已停止。")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # 双击运行时窗口不至于一闪而过
        print("启动失败:", e)
        input("按回车键退出...")
