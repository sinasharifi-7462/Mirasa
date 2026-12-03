# -*- coding: utf-8 -*-
"""
Script to generate publication-grade Persian engineering diagrams for Phase 1:
1. diagram_savd_schematic_persian.png: Closed-loop mechatronic architecture of SAVD.
2. diagram_chatter_stability_persian.png: Stability Lobe Diagram (SLD) comparing passive vs active SAVD.
100% Persian typography, Vazirmatn font, zero bidi bugs, flawless spacing.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.font_manager as fm
import arabic_reshaper
from bidi.algorithm import get_display

VAZIR_REG = r"C:\Users\Amirali Navidi\AppData\Local\Microsoft\Windows\Fonts\Vazirmatn-Regular.ttf"
VAZIR_BOLD = r"C:\Users\Amirali Navidi\AppData\Local\Microsoft\Windows\Fonts\Vazirmatn-SemiBold.ttf"
VAZIR_MED = r"C:\Users\Amirali Navidi\AppData\Local\Microsoft\Windows\Fonts\Vazirmatn-Medium.ttf"

fp_reg = fm.FontProperties(fname=VAZIR_REG)
fp_bold = fm.FontProperties(fname=VAZIR_BOLD)
fp_med = fm.FontProperties(fname=VAZIR_MED)

PERSIAN_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

def to_fa_digits(text):
    return str(text).translate(PERSIAN_DIGITS)

def fa(text):
    if not text:
        return ""
    configuration = {
        'delete_harakat': False,
        'support_ligatures': True,
    }
    reshaper = arabic_reshaper.ArabicReshaper(configuration=configuration)
    return get_display(reshaper.reshape(text))

def generate_schematic(out_path):
    fig, ax = plt.subplots(figsize=(11.5, 5.2), dpi=300)
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 5.2)
    ax.axis('off')

    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    # Color palette
    c_blue_b = '#003366'
    c_blue_bg = '#F0F4F8'
    c_orange_b = '#C66900'
    c_orange_bg = '#FFF8E1'
    c_green_b = '#2E7D32'
    c_green_bg = '#E8F5E9'
    c_purple_b = '#4A148C'
    c_purple_bg = '#F3E5F5'
    c_red_b = '#B71C1C'
    c_red_bg = '#FFEBEE'
    c_teal_b = '#00695C'
    c_teal_bg = '#E0F2F1'

    # Box dimensions
    bw, bh = 2.7, 1.75

    # 1. Top Left: Workpiece
    r1 = patches.FancyBboxPatch((0.5, 2.95), bw, bh, boxstyle='round,pad=0.12',
                               facecolor=c_blue_bg, edgecolor=c_blue_b, linewidth=1.8)
    ax.add_patch(r1)
    ax.text(1.85, 4.35, fa('قطعه‌کار منعطف صنعتی'), ha='center', va='center',
            fontproperties=fp_bold, fontsize=10.5, color=c_blue_b)
    ax.text(1.85, 3.95, fa('شفت روتور توربین بخار و گاز'), ha='center', va='center',
            fontproperties=fp_med, fontsize=9, color='#1A237E')
    ax.text(1.85, 3.42, fa('نسبت طول به قطر فراتر از ۸') + '\n' + fa('افت شدید سختی خمشی در مقطع میانی'),
            ha='center', va='center', fontproperties=fp_reg, fontsize=8.5, color='#37474F')

    # 2. Top Center: Cutting Zone & Tool
    r2 = patches.FancyBboxPatch((4.4, 2.95), bw, bh, boxstyle='round,pad=0.12',
                               facecolor=c_orange_bg, edgecolor=c_orange_b, linewidth=1.8)
    ax.add_patch(r2)
    ax.text(5.75, 4.35, fa('فرآیند براده‌برداری و نوک ابزار'), ha='center', va='center',
            fontproperties=fp_bold, fontsize=10.5, color='#BF360C')
    ax.text(5.75, 3.95, fa('مدولاسیون لحظه‌ای ضخامت براده'), ha='center', va='center',
            fontproperties=fp_med, fontsize=9, color='#4E342E')
    ax.text(5.75, 3.42, fa('تولید نیروی نوسانی چتر باززایی') + '\n' + fa('رشد نمایی دامنه ارتعاشات سازه'),
            ha='center', va='center', fontproperties=fp_reg, fontsize=8.5, color='#3E2723')

    # 3. Top Right: Sensor Array
    r3 = patches.FancyBboxPatch((8.3, 2.95), bw, bh, boxstyle='round,pad=0.12',
                               facecolor=c_green_bg, edgecolor=c_green_b, linewidth=1.8)
    ax.add_patch(r3)
    ax.text(9.65, 4.35, fa('مجموعه حسگرهای پایش پیوسته'), ha='center', va='center',
            fontproperties=fp_bold, fontsize=10.5, color=c_green_b)
    ax.text(9.65, 3.95, fa('پروب‌های غیرتماسی جریان گردابی'), ha='center', va='center',
            fontproperties=fp_med, fontsize=9, color='#1B5E20')
    ax.text(9.65, 3.42, fa('اندازه‌گیری خیز شفت بدون سایش') + '\n' + fa('+ شتاب‌سنج مینیاتوری در قلم‌گیر'),
            ha='center', va='center', fontproperties=fp_reg, fontsize=8.5, color='#2E7D32')

    # 4. Bottom Right: Real-time Controller
    r4 = patches.FancyBboxPatch((8.3, 0.45), bw, bh, boxstyle='round,pad=0.12',
                               facecolor=c_purple_bg, edgecolor=c_purple_b, linewidth=1.8)
    ax.add_patch(r4)
    ax.text(9.65, 1.85, fa('واحد پردازش و کنترل بلادرنگ'), ha='center', va='center',
            fontproperties=fp_bold, fontsize=10.5, color=c_purple_b)
    ax.text(9.65, 1.45, fa('پردازشگر سریع دیجیتال و') + ' FPGA', ha='center', va='center',
            fontproperties=fp_med, fontsize=9, color='#311B92')
    ax.text(9.65, 0.92, fa('الگوریتم کنترلی فیلتر تطبیقی پیش‌بین') + '\n' + fa('تأخیر کل حلقه کنترلی کمتر از ۱۵ میکروثانیه'),
            ha='center', va='center', fontproperties=fp_reg, fontsize=8.5, color='#4A148C')

    # 5. Bottom Center: Active Damper & Actuator
    r5 = patches.FancyBboxPatch((4.4, 0.45), bw, bh, boxstyle='round,pad=0.12',
                               facecolor=c_red_bg, edgecolor=c_red_b, linewidth=1.8)
    ax.add_patch(r5)
    ax.text(5.75, 1.85, fa('قلم‌گیر فعال هوشمند ارتعاشات'), ha='center', va='center',
            fontproperties=fp_bold, fontsize=10.5, color=c_red_b)
    ax.text(5.75, 1.45, fa('محرک پیزوالکتریک توان‌بالا') + ' (PZT)', ha='center', va='center',
            fontproperties=fp_med, fontsize=9, color='#880E4F')
    ax.text(5.75, 0.92, fa('نیروی مسدودکننده فراتر از ۵ کیلونیوتن') + '\n' + fa('پاسخ فرکانسی دینامیکی تا ۱۰ کیلوهرتز'),
            ha='center', va='center', fontproperties=fp_reg, fontsize=8.5, color='#B71C1C')

    # 6. Bottom Left: Operational Outcome
    r6 = patches.FancyBboxPatch((0.5, 0.45), bw, bh, boxstyle='round,pad=0.12',
                               facecolor=c_teal_bg, edgecolor=c_teal_b, linewidth=1.8)
    ax.add_patch(r6)
    ax.text(1.85, 1.85, fa('دستاورد و خروجی عملیاتی'), ha='center', va='center',
            fontproperties=fp_bold, fontsize=10.5, color=c_teal_b)
    ax.text(1.85, 1.45, fa('سرکوب کامل چتر خودبرانگیخته'), ha='center', va='center',
            fontproperties=fp_med, fontsize=9, color='#004D40')
    ax.text(1.85, 0.92, fa('کاهش بیش از ۷۵٪ دامنه ارتعاشات') + '\n' + fa('افزایش ۳ برابری عمق برش پایدار'),
            ha='center', va='center', fontproperties=fp_reg, fontsize=8.5, color='#004D40')

    # Connecting Arrows
    arr_kw = dict(arrowstyle='->,head_width=0.45,head_length=0.65', lw=2.0, color='#37474F')
    arr_act = dict(arrowstyle='->,head_width=0.48,head_length=0.7', lw=2.5, color='#C62828')

    # Arrow 1: Box 1 -> Box 2 (x: 3.2 to 4.4, center=3.8)
    ax.annotate('', xy=(4.4, 3.82), xytext=(3.2, 3.82), arrowprops=arr_kw)
    ax.text(3.8, 4.08, fa('درگیری برشی'), ha='center', va='bottom',
            fontproperties=fp_bold, fontsize=8.5, color='#37474F')

    # Arrow 2: Box 2 -> Box 3 (x: 7.1 to 8.3, center=7.7)
    ax.annotate('', xy=(8.3, 3.82), xytext=(7.1, 3.82), arrowprops=arr_kw)
    ax.text(7.7, 4.08, fa('پایش پیوسته خیز'), ha='center', va='bottom',
            fontproperties=fp_bold, fontsize=8.5, color='#37474F')

    # Arrow 3: Box 3 -> Box 4 (downward at x=9.65, y: 2.95 to 2.20)
    ax.annotate('', xy=(9.65, 2.20), xytext=(9.65, 2.95), arrowprops=arr_kw)
    ax.text(9.90, 2.58, fa('نمونه‌برداری ۱۰۰ کیلوهرتز'), ha='left', va='center',
            fontproperties=fp_bold, fontsize=8.5, color='#1B5E20')

    # Arrow 4: Box 4 -> Box 5 (leftward at y=1.32, x: 8.3 to 7.1, center=7.7)
    ax.annotate('', xy=(7.1, 1.32), xytext=(8.3, 1.32), arrowprops=arr_kw)
    ax.text(7.7, 1.62, fa('فرمان ولتاژ کنترلی'), ha='center', va='bottom',
            fontproperties=fp_bold, fontsize=8.5, color='#4A148C')

    # Arrow 5: Box 5 -> Box 2 (upward active force at x=5.75, y: 2.20 to 2.95)
    ax.annotate('', xy=(5.75, 2.95), xytext=(5.75, 2.20), arrowprops=arr_act)
    ax.text(6.0, 2.58, fa('اعمال نیروی پادارتعاش خلاف فاز'), ha='left', va='center',
            fontproperties=fp_bold, fontsize=8.5, color='#C62828')

    # Arrow 6: Box 5 -> Box 6 (leftward at y=1.32, x: 4.4 to 3.2, center=3.8)
    ax.annotate('', xy=(3.2, 1.32), xytext=(4.4, 1.32), arrowprops=arr_kw)
    ax.text(3.8, 1.62, fa('تثبیت پایدار فرآیند'), ha='center', va='bottom',
            fontproperties=fp_bold, fontsize=8.5, color='#00695C')

    plt.tight_layout()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Generated schematic at: {out_path}")

def generate_stability_lobes(out_path):
    rpm = np.linspace(600, 3000, 1500)
    fn = 220.0  # Dominant bending resonance frequency (Hz)
    
    # Generate realistic chatter stability lobes across all k
    b_lim_passive = 1.15
    lobes_pass = np.full_like(rpm, 10.0)
    for k in range(3, 28):
        f_ratio = (60.0 * fn) / rpm
        diff = np.abs(f_ratio - k)
        val = b_lim_passive * (1.0 + 3.4 * (diff ** 1.3))
        lobes_pass = np.minimum(lobes_pass, val)
    lobes_pass = np.clip(lobes_pass, 1.15, 4.6)

    # Active stability boundary with SAVD (3x increase in b_lim)
    b_lim_active = 3.65
    lobes_act = np.full_like(rpm, 10.0)
    for k in range(3, 28):
        f_ratio = (60.0 * fn) / rpm
        diff = np.abs(f_ratio - k)
        val = b_lim_active * (1.0 + 2.8 * (diff ** 1.3))
        lobes_act = np.minimum(lobes_act, val)
    lobes_act = np.clip(lobes_act, 3.65, 7.8)

    fig, ax = plt.subplots(figsize=(9.4, 4.4), dpi=300)
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FAFAFA')

    # Shaded regions first
    ax.fill_between(rpm, 0, lobes_pass, color='#E8F5E9', alpha=0.7,
                    label=fa('ناحیه پایدار براده‌برداری سنتی (تراشکاری بدون چتر)'))
    ax.fill_between(rpm, lobes_pass, lobes_act, color='#BBDEFB', alpha=0.6,
                    label=fa('ناحیه پایداری افزوده با سامانه فعال هوشمند (افزایش ۳ برابری عمق برش)'))
    ax.fill_between(rpm, lobes_act, 8.5, color='#FFEBEE', alpha=0.45,
                    label=fa('ناحیه ناپایداری خودبرانگیخته (چتر مخرب و شکست ابزار)'))

    # Curves
    ax.plot(rpm, lobes_pass, color='#D32F2F', linestyle='--', linewidth=2.2,
            label=fa('مرز پایداری سنتی (بدون دمپر فعال)'))
    ax.plot(rpm, lobes_act, color='#0D47A1', linestyle='-', linewidth=2.6,
            label=fa('مرز پایداری گسترش‌یافته با سامانه میراگر فعال هوشمند'))

    # Highlight box in center (safe in light blue area: y=3.0)
    ax.text(1800, 3.0, fa('افزایش بیش از ۳ برابری عمق برش پایدار با سامانه میراگر فعال'),
            ha='center', va='center', fontproperties=fp_bold, fontsize=10, color='#0D47A1',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#E3F2FD', edgecolor='#1976D2', linewidth=1.5, alpha=0.95))

    # Safe text placements
    ax.text(1000, 8.0, fa('ناحیه چتر مخرب و امواج سطحی نامطلوب'),
            ha='center', va='center', fontproperties=fp_bold, fontsize=9.5, color='#C62828')
    ax.text(2450, 0.55, fa('ناحیه کاملاً ایمن براده‌برداری'),
            ha='center', va='center', fontproperties=fp_bold, fontsize=9.5, color='#2E7D32')

    # Axis limits & ticks
    ax.set_xlim(600, 3000)
    ax.set_ylim(0, 8.5)

    x_ticks = [600, 1000, 1500, 2000, 2500, 3000]
    ax.set_xticks(x_ticks)
    ax.set_xticklabels([to_fa_digits(x) for x in x_ticks], fontproperties=fp_bold, fontsize=10)

    y_ticks = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    ax.set_yticks(y_ticks)
    ax.set_yticklabels([to_fa_digits(y) for y in y_ticks], fontproperties=fp_bold, fontsize=10)

    # Axis Labels & Title in 100% pure, elegant Persian
    ax.set_xlabel(fa('سرعت دورانی اسپیندل تراش [دور بر دقیقه]'),
                  fontproperties=fp_bold, fontsize=11, labelpad=8, color='#003366')
    ax.set_ylabel(fa('عمق برش محوری بحرانی [میلی‌متر]'),
                  fontproperties=fp_bold, fontsize=11, labelpad=8, color='#003366')
    ax.set_title(fa('نمودار تحلیلی لوب‌های پایداری در تراشکاری سنگین شفت‌های منعطف صنعتی'),
                 fontproperties=fp_bold, fontsize=11.5, pad=12, color='#003366')

    ax.grid(True, linestyle=':', alpha=0.7, color='#B0BEC5')
    ax.legend(loc='upper right', prop=fp_med, fontsize=9.2, framealpha=0.95, edgecolor='#90A4AE')

    plt.tight_layout()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Generated stability lobes at: {out_path}")

if __name__ == "__main__":
    targets = [
        ("Phase 1/Deliverables/figures/diagram_savd_schematic_persian.png",
         "Phase 1/Deliverables/figures/diagram_chatter_stability_persian.png"),
        ("Shared Assets/diagram_savd_schematic_persian.png",
         "Shared Assets/diagram_chatter_stability_persian.png"),
        ("Phase 1/Deliverables/Startup_Navidi_Ph1/01_گزارش_موضوع_Report/figures/diagram_savd_schematic_persian.png",
         "Phase 1/Deliverables/Startup_Navidi_Ph1/01_گزارش_موضوع_Report/figures/diagram_chatter_stability_persian.png")
    ]
    for sch_p, lob_p in targets:
        generate_schematic(sch_p)
        generate_stability_lobes(lob_p)
