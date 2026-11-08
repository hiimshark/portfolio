import base64
import os
import subprocess

def get_b64(path, mime):
    with open(path, 'rb') as f:
        data = f.read()
    b64_str = base64.b64encode(data).decode('utf-8')
    return f"data:{mime};base64,{b64_str}"

base_dir = "C:/Users/txt64/.gemini/antigravity/scratch/hybrid-marketer-portfolio"
avatar_b64 = get_b64(os.path.join(base_dir, "candidate_avatar.jpg"), "image/jpeg")
qr_port_b64 = get_b64(os.path.join(base_dir, "qr_portfolio.png"), "image/png")
qr_canva_b64 = get_b64(os.path.join(base_dir, "qr_canva.png"), "image/png")

html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=1414, height=1000, initial-scale=1.0">
  <title>Lê Hoàng Vũ - Y2K Aesthetic Creative CV</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Alex+Brush&family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..900;1,6..96,400..900&family=Dancing+Script:wght@600;700&family=Italiana&family=JetBrains+Mono:wght@400;600;700&family=Playfair+Display:ital,wght@0,400..900;1,400..900&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    @page {{
      size: A4 landscape;
      margin: 0;
    }}
    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}
    body {{
      width: 1414px;
      height: 1000px;
      margin: 0;
      padding: 0;
      background: #FFFFFF;
      font-family: 'Plus Jakarta Sans', sans-serif;
      color: #1F1535;
      overflow: hidden;
      position: relative;
    }}
    .font-serif-display {{
      font-family: 'Playfair Display', serif;
    }}
    .font-fluid {{
      font-family: 'Bodoni Moda', 'Playfair Display', serif;
    }}
    .font-cursive {{
      font-family: 'Dancing Script', 'Alex Brush', cursive;
    }}
    .font-mono-code {{
      font-family: 'JetBrains Mono', monospace;
    }}

    /* Pill Badges */
    .pill-badge {{
      background: #241643;
      color: #FFFFFF;
      padding: 4px 13px 4px 9px;
      border-radius: 9999px;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.3px;
    }}
    
    /* Timeline */
    .timeline-item {{
      position: relative;
      padding-left: 18px;
    }}
    .timeline-item::before {{
      content: '';
      position: absolute;
      left: 0;
      top: 5px;
      width: 7.5px;
      height: 7.5px;
      border-radius: 50%;
      background: #241643;
    }}
    .timeline-line {{
      position: absolute;
      left: 3px;
      top: 13px;
      bottom: -6px;
      width: 1.5px;
      background: #A08CD2;
    }}

    /* App Icons */
    .app-icon-squircle {{
      width: 58px;
      height: 58px;
      border-radius: 14px;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 4px 10px rgba(36, 22, 67, 0.12);
      position: relative;
    }}

    /* Checkerboard Pattern */
    .checkerboard {{
      display: grid;
      grid-template-columns: repeat(8, 7px);
      grid-template-rows: repeat(2, 7px);
    }}
    .checkerboard div:nth-child(odd) {{
      background: #3B2568;
    }}
    .checkerboard div:nth-child(even) {{
      background: #EAE4F5;
    }}
  </style>
</head>
<body class="flex items-center justify-center p-6">

  <!-- OUTER Y2K DECORATIVE CONTAINER -->
  <div class="relative w-[1366px] h-[952px] border-[2.5px] border-[#3B2568] rounded-[24px] bg-white p-7 flex flex-col justify-between">
    
    <!-- CORNER & BORDER ORNAMENTS -->
    <!-- Top-Left Corner Doodles -->
    <div class="absolute top-3 left-4 flex items-center gap-2 text-[#3B2568]">
      <svg class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="#3B2568" stroke-width="2">
        <path d="M12 3a9 9 0 1 0 9 9c0-.46-.04-.92-.1-1.36a5.389 5.389 0 0 1-4.4 2.26 5.403 5.403 0 0 1-3.14-9.8c-.44-.06-.9-.1-1.36-.1z"/>
      </svg>
      <svg class="w-4 h-4" viewBox="0 0 24 24" fill="#3B2568">
        <path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/>
      </svg>
      <span class="text-xs tracking-widest font-bold">»»»</span>
      <svg class="w-5 h-5 text-[#6D4CA8]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/>
      </svg>
      <span class="text-[10px] tracking-widest font-mono text-[#3B2568]">++++</span>
      <svg class="w-4 h-4 text-[#3B2568]" viewBox="0 0 24 24" fill="currentColor">
        <path d="M12 2 L14 10 L22 12 L14 14 L12 22 L10 14 L2 12 L10 10 Z"/>
      </svg>
    </div>

    <!-- Top-Right Corner Doodles -->
    <div class="absolute top-3 right-4 flex items-center gap-2.5 text-[#3B2568]">
      <svg class="w-4 h-4 text-[#6D4CA8]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/>
      </svg>
      <svg class="w-6 h-6 text-[#3B2568]" viewBox="0 0 36 36" fill="none" stroke="currentColor" stroke-width="1.8">
        <path d="M6 14 L10 6 L16 11 Q18 10 20 10 Q22 10 24 11 L30 6 L34 14 Q36 24 18 29 Q0 24 6 14 Z"/>
        <rect x="9" y="15" width="8" height="5" rx="2" fill="#3B2568"/>
        <rect x="19" y="15" width="8" height="5" rx="2" fill="#3B2568"/>
        <line x1="17" y1="17.5" x2="19" y2="17.5" stroke="#3B2568" stroke-width="2"/>
        <path d="M15 24 Q18 26 21 24" stroke="#3B2568" stroke-width="1.5" stroke-linecap="round"/>
      </svg>
      <svg class="w-4 h-4 text-[#8C6CC4]" viewBox="0 0 24 24" fill="currentColor">
        <path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/>
      </svg>
      <svg class="w-4 h-4 text-[#3B2568]" viewBox="0 0 24 24" fill="currentColor">
        <path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/>
      </svg>
    </div>

    <!-- Left Border Doodles -->
    <div class="absolute left-2 top-[300px] flex flex-col items-center gap-4 text-[#6D4CA8]">
      <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/></svg>
      <div class="w-3 h-3 rounded-full border border-dashed border-[#3B2568]"></div>
      <svg class="w-3.5 h-3.5 text-[#3B2568]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>
      <span class="text-[9px] font-bold text-[#3B2568]">✕</span>
    </div>

    <!-- Right Border Doodles -->
    <div class="absolute right-2 top-[340px] flex flex-col items-center gap-4 text-[#6D4CA8]">
      <svg class="w-3.5 h-3.5 text-[#3B2568]" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/></svg>
      <svg class="w-4 h-4 text-[#8C6CC4]" viewBox="0 0 24 24" fill="currentColor"><path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/></svg>
      <div class="w-3 h-3 rounded-full border border-dashed border-[#3B2568]"></div>
      <svg class="w-3.5 h-3.5 text-[#3B2568]" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/></svg>
    </div>

    <!-- Bottom Border Doodles & Checkerboard -->
    <div class="absolute bottom-2.5 left-4 flex items-center gap-2">
      <div class="checkerboard">
        <div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div>
        <div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div>
      </div>
      <svg class="w-4 h-4 text-[#3B2568]" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/></svg>
      <span class="text-xs text-[#3B2568] tracking-widest font-bold">»»»</span>
      <svg class="w-4 h-4 text-[#6D4CA8]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/>
      </svg>
      <span class="text-[9px] tracking-widest text-[#3B2568]">---------</span>
      <svg class="w-4 h-4 text-[#3B2568]" viewBox="0 0 24 24" fill="none" stroke="#3B2568" stroke-width="2">
        <path d="M12 3a9 9 0 1 0 9 9c0-.46-.04-.92-.1-1.36a5.389 5.389 0 0 1-4.4 2.26 5.403 5.403 0 0 1-3.14-9.8c-.44-.06-.9-.1-1.36-.1z"/>
      </svg>
    </div>

    <div class="absolute bottom-2.5 right-4 flex items-center gap-2">
      <svg class="w-4 h-4 text-[#3B2568]" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/></svg>
      <div class="checkerboard">
        <div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div>
        <div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div>
      </div>
    </div>


    <!-- ==================== TOP SECTION: NAME & CANDIDATE PHOTO ==================== -->
    <div class="flex items-start justify-between px-2 pt-1">
      
      <!-- TOP LEFT: CANDIDATE NAME & SUBTITLE & CONTACT -->
      <div class="flex flex-col pt-1">
        <!-- Main Name Styling -->
        <div class="flex items-baseline gap-3">
          <span class="font-serif-display text-[48px] font-bold tracking-[2px] text-[#1F1535] leading-none">
            Lê Hoàng
          </span>
          <span class="font-fluid text-[82px] font-black tracking-[-1px] text-[#241643] leading-none" style="font-family: 'Bodoni Moda', serif; font-style: italic;">
            VŨ
          </span>
        </div>

        <!-- Cursive Subtitle -->
        <div class="font-cursive text-[30px] text-[#442A75] -mt-1 font-bold tracking-wide">
          Digital Marketing Specialist & Content Creator
        </div>

        <!-- Contact Pill Row -->
        <div class="flex items-center gap-6 mt-3 text-[13px] font-medium text-[#2E1D52]">
          <!-- Phone -->
          <div class="flex items-center gap-2">
            <div class="w-5 h-5 rounded-full border-[1.5px] border-[#3B2568] flex items-center justify-center">
              <svg class="w-3 h-3 text-[#3B2568]" viewBox="0 0 24 24" fill="currentColor">
                <path d="M6.62 10.79a15.053 15.053 0 006.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>
              </svg>
            </div>
            <span class="font-bold tracking-wider">0328206839</span>
          </div>

          <!-- Email -->
          <div class="flex items-center gap-2">
            <div class="w-5 h-5 rounded-full border-[1.5px] border-[#3B2568] flex items-center justify-center">
              <svg class="w-3 h-3 text-[#3B2568]" viewBox="0 0 24 24" fill="currentColor">
                <path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/>
              </svg>
            </div>
            <span class="font-semibold">txt6485@gmail.com</span>
          </div>

          <!-- Location & Education -->
          <div class="flex items-center gap-2 text-[#5A4582]">
            <div class="w-5 h-5 rounded-full border-[1.5px] border-[#5A4582] flex items-center justify-center">
              <svg class="w-3 h-3 text-[#5A4582]" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/>
              </svg>
            </div>
            <span>Tân Phú, TP.HCM • ĐH Văn Hiến (GPA 3.1)</span>
          </div>
        </div>

      </div>

      <!-- TOP RIGHT: ARCHED CANDIDATE PHOTO -->
      <div class="relative pr-4">
        <!-- Floating Sparkles around photo -->
        <svg class="absolute -top-3 -left-3 w-5 h-5 text-[#8C6CC4] animate-pulse" viewBox="0 0 24 24" fill="currentColor">
          <path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/>
        </svg>
        <svg class="absolute -bottom-2 -left-3 w-4 h-4 text-[#3B2568]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/>
        </svg>
        <svg class="absolute top-1/2 -right-3 w-4 h-4 text-[#8C6CC4]" viewBox="0 0 24 24" fill="currentColor">
          <path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/>
        </svg>

        <!-- Arched Image Container -->
        <div class="w-[175px] h-[215px] rounded-t-[88px] rounded-b-[10px] border-[2.5px] border-[#3B2568] overflow-hidden bg-gradient-to-b from-[#D4C3EE] to-[#EBE3F8] shadow-md flex items-end justify-center">
          <img src="{avatar_b64}" alt="Lê Hoàng Vũ" class="w-full h-full object-cover object-top filter contrast-[1.03]">
        </div>
      </div>

    </div>


    <!-- ==================== MIDDLE & LOWER SECTION GRID ==================== -->
    <div class="grid grid-cols-12 gap-8 px-2 mt-2 flex-1 items-start">
      
      <!-- ================= LEFT COLUMN (7 COLS): MỤC TIÊU + KINH NGHIỆM + KỸ NĂNG MỀM ================= -->
      <div class="col-span-7 flex flex-col justify-between h-full space-y-3.5 pr-2">
        
        <!-- SECTION 1: MỤC TIÊU -->
        <div>
          <div class="pill-badge mb-1.5">
            <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
              <circle cx="12" cy="12" r="10"/>
              <circle cx="12" cy="12" r="6"/>
              <circle cx="12" cy="2"/>
            </svg>
            <span>Mục tiêu</span>
          </div>

          <div class="pl-2 space-y-1.5 text-[12.5px] leading-relaxed text-[#2D1D50]">
            <div>
              <span class="font-serif-display font-bold text-[#1F1535] text-[13px]">Mục tiêu ngắn hạn:</span>
              <p class="text-[12px] text-[#443366] leading-normal pl-2 mt-0.5">
                • Tích lũy kinh nghiệm thực chiến trong môi trường Digital Marketing chuyên nghiệp.<br>
                • Đáp ứng xuất sắc các chỉ tiêu KPI doanh nghiệp đề ra để trở thành nhân sự chủ lực.
              </p>
            </div>
            <div>
              <span class="font-serif-display font-bold text-[#1F1535] text-[13px]">Mục tiêu dài hạn:</span>
              <p class="text-[12px] text-[#443366] leading-normal pl-2 mt-0.5">
                • Trở thành <strong>Digital Marketing Specialist & Growth Marketer</strong> toàn diện.<br>
                • Dẫn dắt chiến lược Marketing đa kênh, kết hợp sáng tạo nội dung, phân tích dữ liệu và công nghệ tự động hóa để thúc đẩy tăng trưởng doanh thu bền vững.
              </p>
            </div>
          </div>
        </div>

        <!-- SECTION 2: KINH NGHIỆM & KỸ NĂNG CHUYÊN MÔN (2 NEAT SUB-COLUMNS) -->
        <div>
          <div class="pill-badge mb-1.5">
            <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/>
            </svg>
            <span>Kinh nghiệm</span>
          </div>

          <div class="grid grid-cols-2 gap-4 pl-2 text-[12px] leading-snug text-[#342459]">
            <!-- Sub-Col 1: Ads & Content -->
            <div class="space-y-1 border-r border-[#D9CEEF] pr-3">
              <div>• Thiết kế giao diện web UI/UX</div>
              <div>• Thiết lập & tối ưu Facebook Ads</div>
              <div>• Lên kế hoạch nội dung đa kênh</div>
              <div>• Kịch bản video ngắn TikTok & Reels</div>
              <div>• Dựng video chuyên nghiệp CapCut</div>
              <div>• Thiết kế ấn phẩm quảng cáo Canva</div>
              <div>• Viết bài Copywriting theo AIDA</div>
              <div>• Tối ưu hook 3 giây giữ chân người xem</div>
            </div>

            <!-- Sub-Col 2: Web, Tracking & Data -->
            <div class="space-y-1 pl-1">
              <div>• Lập trình web (HTML/CSS/JS)</div>
              <div>• Cấu hình Meta Pixel & CAPI server</div>
              <div>• Cấu hình Google Analytics 4 (GA4)</div>
              <div>• Tối ưu tỷ lệ chuyển đổi đơn hàng (CRO)</div>
              <div>• Truy vấn và trích xuất dữ liệu SQL</div>
              <div>• Phân tích hiệu suất dữ liệu với Python</div>
              <div>• Tự động hóa quy trình với AI Agents</div>
              <div>• Tối ưu tốc độ tải trang đích (<0.9s)</div>
            </div>
          </div>
        </div>

        <!-- SECTION 3: KĨ NĂNG MỀM -->
        <div>
          <div class="pill-badge mb-1.5">
            <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
              <path d="M9 18h6m-4 4h2m-7-9a6 6 0 1110 0c-.8 1-1.5 2.5-1.5 4h-7c0-1.5-.7-3-1.5-4z"/>
            </svg>
            <span>Kĩ năng mềm</span>
          </div>
          <div class="pl-2 text-[12px] leading-relaxed text-[#3B2B5C] flex items-start gap-2">
            <svg class="w-3.5 h-3.5 text-[#3B2568] flex-shrink-0 mt-0.5" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 2 Q12 12 2 12 Q12 12 12 22 Q12 12 22 12 Q12 12 12 2 Z"/>
            </svg>
            <span>
              Giao tiếp tốt, Tinh sáng tạo cao, Làm việc nhóm tốt, Tinh thần học hỏi, chủ động và quản lý thời gian hiệu quả. Thích nghi nhanh với công nghệ mới và luôn hướng tới kết quả chuyển đổi thực tế.
            </span>
          </div>
        </div>

      </div>


      <!-- ================= RIGHT COLUMN (5 COLS): TIMELINE + QR CODES + 10 APP ICONS ================= -->
      <div class="col-span-5 flex flex-col justify-between h-full space-y-3.5">
        
        <!-- SECTION 4: TIMELINE (QUÁ TRÌNH LÀM VIỆC) + QR CODES SIDE BY SIDE -->
        <div class="flex items-start justify-between gap-3">
          
          <!-- LEFT SUB-COL: TIMELINE -->
          <div class="flex-1">
            <div class="pill-badge mb-2">
              <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                <circle cx="12" cy="8" r="7"/>
                <polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/>
              </svg>
              <span>Quá trình làm việc</span>
            </div>

            <div class="space-y-2.5 pl-1">
              
              <!-- Timeline Item 1 -->
              <div class="timeline-item">
                <div class="timeline-line"></div>
                <div class="font-bold text-[12.5px] text-[#241643]">03/2026 - 11/2026</div>
                <div class="font-semibold text-[11.5px] text-[#3B2568]">Cty Vietastra Global Trading</div>
                <div class="text-[11px] text-[#3D2D5E] leading-snug">
                  Hoàn thiện nội dung Fanpage, kịch bản video TikTok/Reels, copywriting AIDA thúc đẩy chuyển đổi.
                </div>
              </div>

              <!-- Timeline Item 2 -->
              <div class="timeline-item">
                <div class="timeline-line"></div>
                <div class="font-bold text-[12.5px] text-[#241643]">2026</div>
                <div class="font-semibold text-[11.5px] text-[#3B2568]">Dự án Litbook (Sách A.I)</div>
                <div class="text-[11px] text-[#3D2D5E] leading-snug">
                  Sáng tạo kịch bản, dựng video ngắn & chạy Facebook Ads (Reach >120k, CPA 17k, CPM 6.5k).
                </div>
              </div>

              <!-- Timeline Item 3 -->
              <div class="timeline-item">
                <div class="font-bold text-[12.5px] text-[#241643]">2025 - 2026</div>
                <div class="font-semibold text-[11.5px] text-[#3B2568]">CLB Shindou & Freelancer</div>
                <div class="text-[11px] text-[#3D2D5E] leading-snug">
                  Chủ nhiệm CLB 50+ thành viên; lập trình Landing Page & cấu hình tracking Pixel/CAPI.
                </div>
              </div>

            </div>
          </div>

          <!-- RIGHT SUB-COL: 2 QR CODES SIDE BY SIDE UNDER ARCH -->
          <div class="flex flex-col items-center justify-start gap-2 pt-1 pr-2">
            
            <div class="flex items-center gap-2">
              <!-- QR 1: CANVA CV -->
              <div class="flex flex-col items-center">
                <div class="bg-[#241643] text-white text-[9px] font-bold px-2 py-0.5 rounded-full tracking-wider mb-1 uppercase">
                  CANVA
                </div>
                <div class="w-[74px] h-[74px] p-1 border-[1.5px] border-[#3B2568] rounded-[8px] bg-white shadow-sm flex items-center justify-center">
                  <img src="{qr_canva_b64}" alt="Canva CV QR" class="w-full h-full object-contain">
                </div>
              </div>

              <!-- QR 2: PORTFOLIO -->
              <div class="flex flex-col items-center">
                <div class="bg-[#241643] text-white text-[9px] font-bold px-2 py-0.5 rounded-full tracking-wider mb-1 uppercase">
                  PORTFOLIO
                </div>
                <div class="w-[74px] h-[74px] p-1 border-[1.5px] border-[#3B2568] rounded-[8px] bg-white shadow-sm flex items-center justify-center">
                  <img src="{qr_port_b64}" alt="Portfolio QR" class="w-full h-full object-contain">
                </div>
              </div>
            </div>

            <!-- Mini Note Under QR -->
            <span class="text-[10px] font-mono text-[#6D4CA8] font-semibold text-center mt-0.5">
              Quét mã xem trực tuyến
            </span>

          </div>

        </div>

        <!-- SECTION 5: 10 APP ICONS (2 ROWS x 5 COLS) -->
        <div class="pt-1">
          <div class="grid grid-cols-5 gap-2.5">
            
            <!-- ROW 1: Canva, CapCut, Antigravity, ChatGPT, Claude -->
            <!-- 1. CANVA -->
            <div class="app-icon-squircle bg-gradient-to-tr from-[#00C4CC] to-[#7D2AE8]" title="Canva">
              <svg class="w-8 h-8 text-white" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12.01 2C6.49 2 2.02 6.48 2.02 12s4.47 10 9.99 10c5.52 0 10-4.48 10-10S17.53 2 12.01 2zm3.89 13.98c-.46.43-1.09.65-1.89.65-.92 0-1.74-.35-2.46-1.05-.72-.7-1.22-1.63-1.5-2.79-.28-1.16-.31-2.22-.09-3.18.22-.96.69-1.69 1.41-2.19.72-.5 1.57-.75 2.55-.75.76 0 1.41.17 1.95.51.54.34.89.81 1.05 1.41h-1.52c-.11-.27-.3-.49-.57-.66-.27-.17-.6-.26-1-.26-.67 0-1.24.22-1.71.66-.47.44-.77 1.06-.9 1.86-.13.8-.08 1.62.15 2.46.23.84.61 1.48 1.14 1.92.53.44 1.15.66 1.86.66.52 0 .96-.12 1.32-.36.36-.24.62-.57.78-.99h1.53c-.19.7-.58 1.25-1.16 1.67z"/>
              </svg>
            </div>

            <!-- 2. CAPCUT -->
            <div class="app-icon-squircle bg-black" title="CapCut">
              <svg class="w-8 h-8 text-white" viewBox="0 0 24 24" fill="currentColor">
                <path d="M18.8 4.2L12 10.4 5.2 4.2C4.5 3.5 3.3 4 3.3 5v14c0 1 1.2 1.5 1.9.8l6.8-6.2 6.8 6.2c.7.7 1.9.2 1.9-.8V5c0-1-1.2-1.5-1.9-.8z M12 12.3l-5-4.5V6.8l5 4.5 5-4.5v1l-5 4.5z"/>
              </svg>
            </div>

            <!-- 3. ANTIGRAVITY -->
            <div class="app-icon-squircle bg-gradient-to-tr from-[#1E1138] via-[#3B1F70] to-[#5928B1] border border-[#7C4DFF]/40" title="Google Antigravity">
              <svg class="w-8 h-8" viewBox="0 0 32 32" fill="none">
                <ellipse cx="16" cy="16" rx="12" ry="4.5" stroke="#00E5FF" stroke-width="1.8" transform="rotate(-30 16 16)"/>
                <ellipse cx="16" cy="16" rx="12" ry="4.5" stroke="#FF4081" stroke-width="1.8" transform="rotate(30 16 16)"/>
                <circle cx="16" cy="16" r="3.2" fill="#FFFFFF"/>
                <circle cx="16" cy="16" r="5" stroke="#FFFFFF" stroke-width="0.8" opacity="0.6"/>
              </svg>
            </div>

            <!-- 4. CHATGPT -->
            <div class="app-icon-squircle bg-[#10A37F]" title="ChatGPT">
              <svg class="w-8 h-8 text-white" viewBox="0 0 24 24" fill="currentColor">
                <path d="M22.28 10.04a5.83 5.83 0 00-.47-4.47 5.95 5.95 0 00-4.06-2.92 5.88 5.88 0 00-4.75.64 5.86 5.86 0 00-3.66-1.55 5.95 5.95 0 00-5.46 3.6 5.88 5.88 0 00-1.74 4.3 5.94 5.94 0 001.37 5.66 5.84 5.84 0 00.47 4.47 5.95 5.95 0 004.06 2.92 5.88 5.88 0 004.75-.64 5.86 5.86 0 003.66 1.55 5.95 5.95 0 005.46-3.6 5.88 5.88 0 001.74-4.3 5.94 5.94 0 00-1.37-5.66zM13.2 21.05a4.34 4.34 0 01-2.61-.88l.13-.08 4.34-2.5a.8.8 0 00.41-.7v-6.13l1.83 1.06v5.88a4.37 4.37 0 01-4.1 3.35zm-8.3-3.6a4.36 4.36 0 01-.6-2.69l.13.08 4.34 2.5a.81.81 0 00.81 0l5.31-3.07v2.11l-5.1 2.94a4.37 4.37 0 01-4.89-1.87zm-1.07-8.9a4.35 4.35 0 012-1.82v5.18a.8.8 0 00.4.7l5.31 3.06-1.83 1.06-5.09-2.94a4.37 4.37 0 01-.79-5.24zm14.1 2.37l-5.31-3.06 1.83-1.06 5.09 2.94a4.37 4.37 0 01.79 5.24 4.35 4.35 0 01-2 1.82v-5.18a.8.8 0 00-.4-.7zm2.46-2.52l-.13-.08-4.34-2.5a.81.81 0 00-.81 0l-5.31 3.07V6.78l5.1-2.94a4.37 4.37 0 014.89 1.87 4.36 4.36 0 01.6 2.69zm-9.59-1.54l-1.83-1.06v-5.88a4.37 4.37 0 014.1-3.35 4.34 4.34 0 012.61.88l-.13.08-4.34 2.5a.8.8 0 00-.41.7v6.13z"/>
              </svg>
            </div>

            <!-- 5. CLAUDE -->
            <div class="app-icon-squircle bg-[#D97757]" title="Claude AI">
              <svg class="w-8 h-8 text-white" viewBox="0 0 24 24" fill="currentColor">
                <path d="M13.727 3.003c.536.143.91.597.962 1.152l.011.144v4.542l4.086-2.359a1.21 1.21 0 0 1 1.637.44c.31.536.216 1.21-.227 1.637l-.11.096-4.084 2.358 4.084 2.359c.49.283.693.882.5 1.417l-.063.14a1.21 1.21 0 0 1-1.474.623l-.14-.047-4.086-2.36v4.543c0 .59-.427 1.085-1.002 1.185l-.145.013c-.59 0-1.085-.427-1.185-1.002l-.013-.145v-4.543l-4.086 2.36a1.21 1.21 0 0 1-1.637-.44 1.21 1.21 0 0 1 .227-1.637l.11-.096 4.084-2.358-4.084-2.359a1.21 1.21 0 0 1-.5-1.417l.063-.14c.23-.526.797-.833 1.36-.72l.14.047 4.086 2.36V4.3c0-.59.427-1.085 1.002-1.185l.145-.013z"/>
              </svg>
            </div>


            <!-- ROW 2: Meta Ads, Web, Pixel/CAPI, Python, SQL -->
            <!-- 6. META ADS -->
            <div class="app-icon-squircle bg-[#0064E0]" title="Meta Ads">
              <svg class="w-8 h-8 text-white" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12 7.15c-2.45 0-4.3 1.63-5.23 3.53C5.58 8.44 3.75 7.15 1.5 7.15 0 7.15 0 8.65 0 9.85c0 3.3 2.5 6.85 5.5 6.85 2.45 0 4.3-1.63 5.23-3.53.92 2.24 2.75 3.53 5 3.53 1.5 0 3.5-1.1 3.5-3.5 0-3.3-2.5-6.85-5.5-6.85-2.45 0-4.3 1.63-5.23 3.53-.92-2.24-2.75-3.53-5-3.53zm-6.5 7.7c-1.8 0-3.5-2.2-3.5-4.8 0-1.2.6-2.1 1.8-2.1 1.5 0 2.8 1.4 3.6 3.2-.5 2.1-1.2 3.7-1.9 3.7zm13 0c-1.8 0-3.5-2.2-3.5-4.8 0-1.2.6-2.1 1.8-2.1 1.5 0 2.8 1.4 3.6 3.2-.5 2.1-1.2 3.7-1.9 3.7z"/>
              </svg>
            </div>

            <!-- 7. WEB DEV (HTML/CSS/JS) -->
            <div class="app-icon-squircle bg-[#E44D26]" title="Web Frontend (HTML5/JS)">
              <svg class="w-8 h-8 text-white" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="16 18 22 12 16 6"/>
                <polyline points="8 6 2 12 8 18"/>
                <line x1="14" y1="4" x2="10" y2="20"/>
              </svg>
            </div>

            <!-- 8. PIXEL & CAPI TRACKING -->
            <div class="app-icon-squircle bg-[#00A389]" title="Meta Conversions API & Pixel">
              <svg class="w-8 h-8 text-white" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="2"/>
                <path d="M16.24 7.76a6 6 0 0 1 0 8.49m-8.48-.01a6 6 0 0 1 0-8.49m11.31-2.82a10 10 0 0 1 0 14.14m-14.14 0a10 10 0 0 1 0-14.14"/>
              </svg>
            </div>

            <!-- 9. PYTHON -->
            <div class="app-icon-squircle bg-[#3776AB]" title="Python Data Analysis">
              <svg class="w-8 h-8" viewBox="0 0 110 110">
                <path fill="#FFD43B" d="M54.5 11c-14.7 0-13.8 6.4-13.8 6.4l.02 6.6h14.1v2h-19.8c-7.9 0-14.8 4.8-14.8 14.8 0 10 6.5 14.3 14.8 14.3h4.4v-6.3c0-7.2 6.2-13.5 13.5-13.5h19.6c5.9 0 10.7-4.9 10.7-10.8V17.4c0-5.9-4.8-6.4-10.7-6.4H54.5zm-6.2 4.4a2.2 2.2 0 1 1 0 4.4 2.2 2.2 0 0 1 0-4.4z"/>
                <path fill="#306998" d="M55.5 99c14.7 0 13.8-6.4 13.8-6.4l-.02-6.6H55.2v-2h19.8c7.9 0 14.8-4.8 14.8-14.8 0-10-6.5-14.3-14.8-14.3h-4.4v6.3c0 7.2-6.2 13.5-13.5 13.5H37.5c-5.9 0-10.7 4.9-10.7 10.8v7.1c0 5.9 4.8 6.4 10.7 6.4h18zM61.7 94.6a2.2 2.2 0 1 1 0-4.4 2.2 2.2 0 0 1 0 4.4z"/>
              </svg>
            </div>

            <!-- 10. SQL -->
            <div class="app-icon-squircle bg-[#336791]" title="SQL Database Querying">
              <svg class="w-8 h-8 text-white" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <ellipse cx="12" cy="5" rx="9" ry="3"/>
                <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/>
                <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/>
              </svg>
            </div>

          </div>
        </div>

      </div>

    </div>

  </div>

</body>
</html>
"""

output_path = os.path.join(base_dir, "cv_y2k_landscape.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Generated {output_path} successfully!")
