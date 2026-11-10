#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
依 V2.1 批次規格自動裁切 3x3 九宮格、2x2 四宮格與 1x1 單張大圖為 512x512 WebP 檔案，
並直接輸出至對應的 images/words/、images/sentences/ 或 images/communication/ 資料夾。
"""
import os
import sys
from PIL import Image

def crop_grid(src_image_path, grid_size, output_mappings, inset=4, target_size=512):
    im = Image.open(src_image_path).convert("RGB")
    W, H = im.size
    rows, cols = grid_size
    cw, ch = W / cols, H / rows
    for r, c, out_webp_path in output_mappings:
        x0 = int(round(c * cw)) + (inset if c > 0 else 0)
        y0 = int(round(r * ch)) + (inset if r > 0 else 0)
        x1 = int(round((c + 1) * cw)) - (inset if c < cols - 1 else 0)
        y1 = int(round((r + 1) * ch)) - (inset if r < rows - 1 else 0)
        side = min(x1 - x0, y1 - y0)
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        sx0, sy0 = cx - side // 2, cy - side // 2
        crop_im = im.crop((sx0, sy0, sx0 + side, sy0 + side)).resize((target_size, target_size), Image.Resampling.LANCZOS)
        os.makedirs(os.path.dirname(out_webp_path), exist_ok=True)
        crop_im.save(out_webp_path, format="WEBP", quality=90)
        print(f"Saved {out_webp_path} ({os.path.getsize(out_webp_path)} bytes)")
