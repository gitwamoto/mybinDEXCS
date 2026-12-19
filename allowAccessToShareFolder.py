#!/usr/bin/env python
# -*- coding: utf-8 -*-
# allowAccessToShareFolder.py
# by Yukiharu Iwamoto
# 2026/12/19 2:40:12 PM

# 使い方
# (1) 端末で以下を入力し，Enterキーを押す．:
#     sudo python このフォルダまでのパス/allowAccessToShareFolder.py
# (2) パスワードを入力後，Enterキーを押す．

import os
import subprocess
subprocess.run(["gpasswd", "-a", os.getlogin() "vboxsf"], check=True)
