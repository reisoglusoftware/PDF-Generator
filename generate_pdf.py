import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from PIL import Image

def create_pdf_with_screenshots(screenshots_folder, output_pdf):
    # CCNA-SS klasöründeki tüm PNG dosyalarını aldım ve sayısal olarak sıraladım. screenshots_folder = "CCNA-SS"
    screenshots = [f for f in os.listdir(screenshots_folder) if f.endswith('.png')]
    screenshots.sort(key=lambda x: int(x.split('_')[1].split('.')[0]))

    # PDF oluşturdum. 
    c = canvas.Canvas(output_pdf, pagesize=letter)
    c.setFont("Helvetica", 10)  # Her bir resim altına başlık eklemek için yazı tipi ayarladım.
    width, height = letter

    # Her seferinde iki resmi işleyerek PDF'ye ekledim.
    for i in range(0, len(screenshots), 2):
        try:
            # İlk ekran görüntüsünü sayfanın üst kısmına işledim.
            img_path1 = os.path.join(screenshots_folder, screenshots[i])
            img1 = Image.open(img_path1)
            img_width1, img_height1 = img1.size
            
            # İlk resim için ölçeklendirme hesapladım (sayfa yüksekliğinin %40'ı)
            aspect1 = img_width1 / float(img_height1)
            max_width = width * 0.8
            max_height = height * 0.4  # sayfanın %40'ı
            
            if aspect1 > 1:
                new_width1 = min(max_width, img_width1)
                new_height1 = new_width1 / aspect1
            else:
                new_height1 = min(max_height, img_height1)
                new_width1 = new_height1 * aspect1

            # İlk resmi sayfanın üst yarısına yerleştirdim
            x1 = (width - new_width1) / 2
            y1 = height - new_height1 - (height * 0.05)  # Sayfanın üstünden %5 boşluk bıraktım.
            
            # İlk resmi çizdim / ekledim.
            c.drawImage(img_path1, x1, y1, new_width1, new_height1)
            
            # İlk resim için başlık ekledim.
            caption1 = f"{i + 1}. Question"
            caption_width = c.stringWidth(caption1, "Helvetica", 10)
            caption_x1 = (width - caption_width) / 2
            caption_y1 = y1 - 15  # Resmin 15 pixel altına ekledim.
            c.drawString(caption_x1, caption_y1, caption1)
            
            # İkinci ekran görüntüsünü mevcutsa sayfanın alt kısmına işledim
            if i + 1 < len(screenshots):
                img_path2 = os.path.join(screenshots_folder, screenshots[i + 1])
                img2 = Image.open(img_path2)
                img_width2, img_height2 = img2.size
                
                # İkinci resim için ölçeklendirme hesapladım (sayfa yüksekliğinin %40'ı)
                aspect2 = img_width2 / float(img_height2)
                
                if aspect2 > 1:
                    new_width2 = min(max_width, img_width2)
                    new_height2 = new_width2 / aspect2
                else:
                    new_height2 = min(max_height, img_height2)
                    new_width2 = new_height2 * aspect2

                # İkinci resmi sayfanın alt yarısına yerleştirdim
                x2 = (width - new_width2) / 2
                y2 = height * 0.05  # Sayfanın altından %5 boşluk bıraktım.
                
                # İkinci resmi çizdim / ekledim.
                c.drawImage(img_path2, x2, y2, new_width2, new_height2)
                
                # İkinci resim için başlık ekledim.
                caption2 = f"{i + 2}. Question"
                caption_width = c.stringWidth(caption2, "Helvetica", 10)
                caption_x2 = (width - caption_width) / 2
                caption_y2 = y2 - 15  # Resmin 15 pixel altına ekledim.
                c.drawString(caption_x2, caption_y2, caption2)
            
            # Yeni bir sayfa ekledim.
            c.showPage()
            
        except Exception as e:
            print(f"Error processing page {i//2 + 1}: {str(e)}")

    # PDF'yi kaydettim.
    c.save()

if __name__ == "__main__":
    # PATH'leri tanımladım.
    screenshots_folder = "CCNA-SS"
    output_pdf = "CCNA Qs.pdf"
    
    # PDF oluşturma fonksiyonunu çağırdım.
    create_pdf_with_screenshots(screenshots_folder, output_pdf)
    print(f"PDF has been created successfully: {output_pdf}")
