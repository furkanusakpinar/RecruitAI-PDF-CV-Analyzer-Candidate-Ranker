import requests
import os

API_URL = "http://127.0.0.1:8000/api/analyze"
PDF_PATH = "Ahmet_Yilmaz.pdf"

TEMPLATES = [
    {"name": "Python Developer", "text": "En az 2 yıl Python bilen, FastAPI tecrübesi olan, İngilizce seviyesi iyi aday. Docker ve CI/CD süreçlerine hakim, PostgreSQL veritabanı ile çalışmış olması tercih sebebidir."},
    {"name": "React Frontend Dev", "text": "Minimum 3 yıl React.js tecrübesine sahip, TypeScript ve modern CSS pratiklerine hakim, Redux Toolkit veya Zustand kullanmış. Responsive tasarım yapabilen ve Figma tasarımlarını kodlayabilen aday."},
    {"name": "DevOps Engineer", "text": "AWS veya GCP bulut altyapılarında deneyimli, Docker ve Kubernetes tecrübesi olan, Jenkins veya GitHub Actions ile CI/CD pipeline'ları kurmuş, Tercihen Terraform tecrübesine sahip takım arkadaşı."},
    {"name": "Data Scientist", "text": "Python, Pandas, NumPy ve Scikit-Learn kütüphanelerine hakim. Derin öğrenme (PyTorch veya TensorFlow) projelerinde çalışmış, veri görselleştirme ve SQL bilgisi olan, analitik düşünebilen aday."},
    {"name": "Mobile Developer", "text": "Flutter veya React Native ile mobil uygulama geliştirme konusunda en az 2 yıl deneyimli, state management (Bloc, Provider veya Redux) yapılarına hakim, hem App Store hem de Play Store'a uygulama çıkma süreçlerini deneyimlemiş aday."},
    {"name": "Node.js Backend Dev", "text": "Node.js ve Express veya NestJS ile backend geliştirmede en az 3 yıl tecrübeli. RESTful API ve WebSocket mimarilerine hakim, MongoDB veya PostgreSQL veritabanları ile çalışmış, Redis ve caching süreçlerini yönetebilen aday."},
    {"name": "Full Stack Dev", "text": "Hem frontend (React, Vue) hem de backend (Node.js, Go veya Python) teknolojilerinde deneyimli. SQL ve NoSQL veritabanlarına hakim, temel düzeyde Docker ve CI/CD süreçlerini bilen, uçtan uca ürün geliştirebilecek aday."},
    {"name": "UI/UX Designer", "text": "Figma, Adobe XD veya Sketch araçlarını profesyonel düzeyde kullanan. Kullanıcı araştırma, wireframing, prototipleme ve kullanıcı testleri süreçlerinde tecrübeli. Tasarımlarını web ve mobil standartlarına uygun üretebilen aday."},
    {"name": "QA Automation Eng", "text": "Yazılım test otomasyonu süreçlerinde en az 2 yıl deneyimli. Selenium, Cypress veya Playwright araçlarıyla test senaryoları yazabilen, Java veya Python dillerine hakim, CI/CD süreçlerine aşina aday."},
    {"name": "Product Manager", "text": "Yazılım ürün yönetimi süreçlerinde en az 3 yıl deneyimli. Scrum/Agile metodolojilerine hakim, Jira veya Asana kullanan. Ürün yol haritası (roadmap) çıkarma, PRD yazma ve paydaş yönetimi tecrübesi olan aday."},
    {"name": "Business Analyst", "text": "İş analizi, gereksinim toplama ve süreç modelleme konularında en az 2 yıl deneyimli. SQL ve veri görselleştirme (BI) araçlarını kullanabilen, iş süreçlerini teknik ekiplere aktarabilen aday."},
    {"name": "Cybersecurity Analyst", "text": "Bilgi güvenliği, sızma testleri (pentest) veya SOC süreçlerinde deneyimli. CEH, OSCP gibi sertifikalara sahip, ağ güvenliği, OWASP Top 10 ve log analizi (SIEM) konularında bilgi sahibi aday."},
    {"name": "HR Specialist", "text": "Teknoloji sektöründe (IT Recruitment) işe alım süreçlerinde en az 2 yıl tecrübeli. Aday tarama, mülakat teknikleri ve iş teklifi süreçlerini yönetmiş, LinkedIn Recruiter araçlarına hakim aday."},
]

def test_templates():
    if not os.path.exists(PDF_PATH):
        print(f"Error: {PDF_PATH} not found. Run create_test_pdfs.py first.")
        return

    print("--- Starting Automated Template Verification ---")
    print(f"Target API Endpoint: {API_URL}")
    print(f"Using CV: {PDF_PATH}\n")

    success_count = 0

    with open(PDF_PATH, "rb") as f:
        pdf_bytes = f.read()

    for idx, tmpl in enumerate(TEMPLATES, 1):
        print(f"[{idx}/{len(TEMPLATES)}] Testing template: '{tmpl['name']}'...")

        files = {"file": (PDF_PATH, pdf_bytes, "application/pdf")}
        data = {"requirements": tmpl["text"]}

        try:
            response = requests.post(API_URL, data=data, files=files)

            if response.status_code == 200:
                result = response.json()
                print(f"  [OK] Success (200 OK)")
                print(f"    Candidate: {result.get('candidate_name')}")
                print(f"    Match Score: {result.get('match_score')}%")
                print(f"    Status: {result.get('status')}")
                print(f"    Missing Skills: {result.get('missing_skills')}")
                success_count += 1
            else:
                print(f"  [FAIL] Failed with status code: {response.status_code}")
                print(f"    Error detail: {response.text}")

        except Exception as e:
            print(f"  [ERROR] Exception occurred: {str(e)}")

        print("-" * 50)

    print(f"\nVerification finished: {success_count}/{len(TEMPLATES)} templates matched successfully.")

if __name__ == "__main__":
    test_templates()
