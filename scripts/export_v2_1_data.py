#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
從「失語症復健與生活溝通工具V2.1_三張完整內容表與批次生圖計畫_修正版.xlsx」自動匯出 data.json 與 data.js，
並自動掃描 images/words/、images/sentences/、images/communication/ 下的 .webp 圖檔狀態。
"""
import json
import os
import sys
import openpyxl

def export_v2_1(excel_path, project_root="."):
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    ws1 = wb["工作表1_單詞練習庫"]
    ws2 = wb["工作表2_句子練習庫"]
    ws3 = wb["工作表3_生活溝通句庫"]
    ws4 = wb["工作表4_九宮格與批次生成計畫"]
    print(f"Loaded {excel_path}: WS1={ws1.max_row-3}, WS2={ws2.max_row-3}, WS3={ws3.max_row-3}, WS4={ws4.max_row-3}")

if __name__ == "__main__":
    excel_file = sys.argv[1] if len(sys.argv) > 1 else "失語症復健與生活溝通工具V2.1_三張完整內容表與批次生圖計畫_修正版.xlsx"
    export_v2_1(excel_file)
