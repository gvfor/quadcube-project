import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the start of the responsive block
start_marker = "/* ===================== RESPONSIVE ===================== */"
end_marker = "</style>"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker, start_idx)

if start_idx != -1 and end_idx != -1:
    new_css = """/* ===================== RESPONSIVE OPTIMIZATIONS ===================== */
        
        /* Ultra-wide screens (1440px and up) */
        @media (min-width: 1440px) {
            .container, .hero-inner, .amme-inner, .ruling-inner, .includes-inner, .experts-inner, .works-inner, .quote-inner, .blog-inner, .contact-inner, .footer-inner {
                max-width: 1400px;
            }
            .hero-title {
                font-size: clamp(76px, 6vw, 96px);
            }
            .hero-oval {
                width: 500px;
                height: 750px;
            }
            .hero-oval img {
                width: 440px;
                height: 610px;
            }
        }

        /* Large screens (1280px - 1439px) */
        @media (max-width: 1439px) {
            .container { padding: 0 40px; }
            .become-heading { font-size: clamp(64px, 7vw, 90px); }
        }

        /* Laptop / Tablet Landscape (1024px - 1279px) */
        @media (max-width: 1279px) {
            .hero-inner {
                padding: 60px 40px 40px;
                gap: 20px;
            }
            .hero-title {
                font-size: clamp(56px, 6vw, 76px);
                max-width: 600px;
            }
            .hero-oval {
                width: 380px;
                height: 560px;
            }
            .hero-oval img {
                width: 330px;
                height: 460px;
            }
            .amme-inner, .ruling-inner {
                gap: 40px;
            }
            .become-heading {
                font-size: clamp(52px, 6.5vw, 80px);
            }
            .become-grid {
                grid-template-columns: repeat(3, 1fr);
            }
            .contact-inner {
                grid-template-columns: 280px 1fr 240px;
                padding: 40px;
                gap: 20px;
            }
            .footer-grid {
                grid-template-columns: 1fr 1fr 1fr 1fr;
                gap: 40px;
            }
            .quote-hero-grid {
                gap: 40px;
            }
            .quote-big {
                font-size: clamp(48px, 5.5vw, 64px) !important;
            }
        }

        /* Tablet Portrait (820px - 1023px) */
        @media (max-width: 1023px) {
            .hero-inner {
                flex-direction: column;
                text-align: center;
                padding: 80px 40px 40px;
            }
            .hero-content {
                max-width: 100%;
                display: flex;
                flex-direction: column;
                align-items: center;
            }
            .hero-title {
                font-size: clamp(48px, 8vw, 64px);
                text-align: center;
                max-width: 100%;
            }
            .hero-actions {
                justify-content: center;
            }
            .hero-image-wrap {
                transform: translateX(0);
                margin-top: 40px;
                justify-content: center;
            }
            .hero-oval {
                width: clamp(300px, 60vw, 400px);
                height: clamp(420px, 80vw, 560px);
            }
            
            .amme-inner {
                grid-template-columns: 1fr;
                text-align: center;
            }
            .amme-image-wrap {
                order: -1;
            }
            .amme-cta {
                display: flex;
                justify-content: center;
            }
            
            .ruling-inner {
                grid-template-columns: 1fr;
                text-align: center;
                padding: 60px 40px;
            }
            .ruling-cta {
                display: flex;
                justify-content: center;
            }
            
            .become-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            
            .experts-grid {
                grid-template-columns: 1fr;
                gap: 24px;
            }
            
            .blog-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            
            .contact-inner {
                grid-template-columns: 1fr;
                text-align: center;
            }
            .contact-logo-box {
                padding: 40px;
            }
            .contact-links-box {
                align-items: center;
            }
            
            .footer-grid {
                grid-template-columns: 1fr 1fr;
                gap: 40px;
            }
            
            .social-row {
                grid-template-columns: repeat(4, 1fr);
            }
            
            .works-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            
            .quote-hero-grid {
                grid-template-columns: 1fr;
                text-align: center;
            }
            .quote-big {
                margin: 0 auto;
                text-align: center;
            }
            .quote-right {
                margin-top: 20px;
            }
            .quote-right-img {
                max-width: 340px;
            }
        }

        /* Mobile Standard (768px & below) */
        @media (max-width: 768px) {
            html, body {
                overflow-x: hidden !important;
                width: 100% !important;
                max-width: 100vw !important;
            }
            
            * {
                box-sizing: border-box !important;
            }
            
            img, svg {
                max-width: 100%;
                height: auto;
                display: block;
            }

            .container, section, .wrapper {
                padding-left: 20px !important;
                padding-right: 20px !important;
            }

            nav {
                padding: 0 20px;
            }
            .nav-links, .nav-cta {
                display: none;
            }
            .nav-hamburger {
                display: flex;
            }

            .hero-inner {
                padding: 80px 20px 40px !important;
            }
            .hero-title-desktop {
                display: none !important;
            }
            .hero-title-mobile {
                display: block !important;
                font-size: clamp(34px, 10vw, 48px) !important;
                line-height: 1 !important;
                white-space: normal !important;
            }
            
            .hero-btn, .course-btn {
                width: 100% !important;
                max-width: 320px !important;
                margin: 0 auto !important;
                height: 60px !important;
                justify-content: center !important;
            }
            
            .hero-actions {
                flex-direction: column !important;
                gap: 16px !important;
                width: 100% !important;
            }

            .hero-oval {
                width: clamp(240px, 80vw, 300px) !important;
                height: clamp(320px, 100vw, 420px) !important;
            }

            .amme-img {
                height: clamp(260px, 60vw, 340px) !important;
            }
            .amme-title {
                font-size: clamp(28px, 7vw, 36px) !important;
                line-height: 1.2 !important;
            }

            .become-section {
                padding: 60px 20px !important;
            }
            .become-heading {
                font-size: clamp(32px, 8vw, 48px) !important;
                white-space: normal !important;
            }
            .become-grid {
                grid-template-columns: 1fr !important;
                margin-top: 30px !important;
            }
            .role-card.apply {
                grid-column: span 1 !important;
            }
            
            /* Floating Assets Mobile */
            .float-clipboard { width: 12%; right: -2%; top: 0%; }
            .float-camera { width: 18%; left: 0%; top: 12%; }
            .float-laptop { width: 14%; left: 32%; top: 8%; }
            .float-lady { width: 7.5%; left: 63.5%; top: 14%; }
            
            .ruling-inner {
                padding: 40px 20px !important;
                display: flex !important;
                flex-direction: column !important;
                gap: 20px !important;
            }
            .ruling-content { display: contents !important; }
            .ruling-title { order: 1 !important; font-size: clamp(28px, 7vw, 36px) !important; margin-bottom: 10px !important;}
            .ruling-body { order: 2 !important; }
            .ruling-image-wrap { order: 3 !important; width: 100% !important; margin: 20px 0 !important; }
            .ruling-cta { order: 4 !important; width: 100% !important; }
            
            .ruling-img {
                width: 100% !important;
                aspect-ratio: 4/3 !important;
                border-radius: 16px !important;
                box-shadow: 0 0 0 4px #5F3D71, 0 0 0 6px #7B4FBE, 0 12px 24px rgba(95, 61, 113, 0.3) !important;
            }
            .ruling-image-wrap > div:not(.ruling-img) { display: none !important; }

            .includes-title {
                font-size: clamp(24px, 8vw, 32px) !important;
                white-space: normal !important;
            }
            .include-card {
                grid-template-columns: 1fr !important;
            }
            .include-img-wrap {
                width: 100% !important;
                height: 200px !important;
                margin: 0 !important;
                border-radius: 0 !important;
            }
            .include-card.teal-card { border-radius: 16px 16px 0 0 !important; }
            .include-card.purple-card { border-radius: 0 0 16px 16px !important; }
            
            .experts-title, .blog-title, .works-title {
                font-size: clamp(28px, 8vw, 36px) !important;
                text-align: center !important;
            }
            
            .expert-card {
                flex-direction: column !important;
                align-items: center !important;
                text-align: center !important;
            }
            
            .blog-grid {
                grid-template-columns: 1fr !important;
            }
            .blog-card-img {
                height: 220px !important;
            }
            
            .works-grid {
                grid-template-columns: 1fr !important;
            }
            
            .contact-inner {
                padding: 24px !important;
                border-radius: 24px !important;
            }
            
            .social-row {
                grid-template-columns: repeat(2, 1fr) !important;
                gap: 16px !important;
            }
            
            .footer-grid {
                grid-template-columns: 1fr !important;
                gap: 30px !important;
                text-align: center !important;
            }
            .footer-col-title {
                margin-bottom: 16px !important;
            }
            .footer-bottom {
                flex-direction: column !important;
                gap: 16px !important;
                text-align: center !important;
            }

            .video-section {
                height: auto !important;
                aspect-ratio: 16/9 !important;
            }
            .video-label {
                font-size: clamp(18px, 5vw, 24px) !important;
            }
            .video-play {
                width: 48px !important;
                height: 48px !important;
            }
        }

        /* Large Mobile (414px) */
        @media (max-width: 414px) {
            .hero-title-mobile { font-size: 38px !important; }
            .become-heading { font-size: 36px !important; }
            .quote-big { font-size: 28px !important; }
        }

        /* Medium Mobile (390px / 375px) */
        @media (max-width: 390px) {
            .hero-title-mobile { font-size: 34px !important; }
            .become-heading { font-size: 32px !important; }
            .quote-big { font-size: 26px !important; }
            .include-name { font-size: 24px !important; }
        }

        /* Small Mobile (360px) */
        @media (max-width: 360px) {
            .hero-title-mobile { font-size: 32px !important; }
            .become-heading { font-size: 30px !important; }
            .ruling-title, .amme-title, .experts-title, .blog-title { font-size: 26px !important; }
        }

        /* Extra Small Mobile (320px) */
        @media (max-width: 320px) {
            .hero-title-mobile { font-size: 28px !important; }
            .become-heading { font-size: 26px !important; }
            .ruling-title, .amme-title, .experts-title, .blog-title { font-size: 24px !important; }
            .hero-oval { width: 200px !important; height: 280px !important; }
            .nav-logo img { max-width: 100px !important; }
            .social-row { grid-template-columns: 1fr !important; }
        }

        /* Premium Menu Polish */
        .mobile-menu {
            background: rgba(26, 26, 46, 0.95) !important;
            backdrop-filter: blur(24px) saturate(180%) !important;
            -webkit-backdrop-filter: blur(24px) saturate(180%) !important;
        }
        .mobile-menu.open a {
            transform: translateY(0) scale(1) !important;
            opacity: 1 !important;
            filter: blur(0px) !important;
        }
        .mobile-menu a {
            transform: translateY(40px) scale(0.95) !important;
            opacity: 0 !important;
            filter: blur(4px) !important;
            transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.6s ease, filter 0.6s ease !important;
        }
        .nav-hamburger span {
            background: #FFFFFF !important;
        }
        .fade-up {
            transition: opacity 0.8s cubic-bezier(0.16, 1, 0.3, 1), transform 0.8s cubic-bezier(0.16, 1, 0.3, 1) !important;
        }
"""
    
    new_content = content[:start_idx] + new_css + "\n    " + content[end_idx:]
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Updated index.html successfully.")
else:
    print("Could not find markers.")