import React, { useState, useRef } from 'react';

const API_BASE_URL = 'http://127.0.0.1:8000';

const TEMPLATES = [
  {
    name: 'Python Developer',
    text: 'En az 2 yıl Python bilen, FastAPI tecrübesi olan, İngilizce seviyesi iyi aday. Docker ve CI/CD süreçlerine hakim, PostgreSQL veritabanı ile çalışmış olması tercih sebebidir.'
  },
  {
    name: 'React Frontend Dev',
    text: 'Minimum 3 yıl React.js tecrübesine sahip, TypeScript ve modern CSS pratiklerine hakim, Redux Toolkit veya Zustand kullanmış. Responsive tasarım yapabilen ve Figma tasarımlarını kodlayabilen aday.'
  },
  {
    name: 'DevOps Engineer',
    text: 'AWS veya GCP bulut altyapılarında deneyimli, Docker ve Kubernetes tecrübesi olan, Jenkins veya GitHub Actions ile CI/CD pipeline\'ları kurmuş, Tercihen Terraform tecrübesine sahip takım arkadaşı.'
  },
  {
    name: 'Data Scientist',
    text: 'Python, Pandas, NumPy ve Scikit-Learn kütüphanelerine hakim. Derin öğrenme (PyTorch veya TensorFlow) projelerinde çalışmış, veri görselleştirme ve SQL bilgisi olan, analitik düşünebilen aday.'
  },
  {
    name: 'Mobile Developer',
    text: 'Flutter veya React Native ile mobil uygulama geliştirme konusunda en az 2 yıl deneyimli, state management (Bloc, Provider veya Redux) yapılarına hakim, hem App Store hem de Play Store\'a uygulama çıkma süreçlerini deneyimlemiş aday.'
  },
  {
    name: 'Node.js Backend Dev',
    text: 'Node.js ve Express veya NestJS ile backend geliştirmede en az 3 yıl tecrübeli. RESTful API ve WebSocket mimarilerine hakim, MongoDB veya PostgreSQL veritabanları ile çalışmış, Redis ve caching süreçlerini yönetebilen aday.'
  },
  {
    name: 'Full Stack Dev',
    text: 'Hem frontend (React, Vue) hem de backend (Node.js, Go veya Python) teknolojilerinde deneyimli. SQL ve NoSQL veritabanlarına hakim, temel düzeyde Docker ve CI/CD süreçlerini bilen, uçtan uca ürün geliştirebilecek aday.'
  },
  {
    name: 'UI/UX Designer',
    text: 'Figma, Adobe XD veya Sketch araçlarını profesyonel düzeyde kullanan. Kullanıcı araştırma, wireframing, prototipleme ve kullanıcı testleri süreçlerinde tecrübeli. Tasarımlarını web ve mobil standartlarına uygun üretebilen aday.'
  },
  {
    name: 'QA Automation Eng',
    text: 'Yazılım test otomasyonu süreçlerinde en az 2 yıl deneyimli. Selenium, Cypress veya Playwright araçlarıyla test senaryoları yazabilen, Java veya Python dillerine hakim, CI/CD süreçlerine aşina aday.'
  },
  {
    name: 'Product Manager',
    text: 'Yazılım ürün yönetimi süreçlerinde en az 3 yıl deneyimli. Scrum/Agile metodolojilerine hakim, Jira veya Asana kullanan. Ürün yol haritası (roadmap) çıkarma, PRD yazma ve paydaş yönetimi tecrübesi olan aday.'
  },
  {
    name: 'Business Analyst',
    text: 'İş analizi, gereksinim toplama ve süreç modelleme konularında en az 2 yıl deneyimli. SQL ve veri görselleştirme (BI) araçlarını kullanabilen, iş süreçlerini teknik ekiplere aktarabilen aday.'
  },
  {
    name: 'Cybersecurity Analyst',
    text: 'Bilgi güvenliği, sızma testleri (pentest) veya SOC süreçlerinde deneyimli. CEH, OSCP gibi sertifikalara sahip, ağ güvenliği, OWASP Top 10 ve log analizi (SIEM) konularında bilgi sahibi aday.'
  },
  {
    name: 'HR Specialist',
    text: 'Teknoloji sektöründe (IT Recruitment) işe alım süreçlerinde en az 2 yıl tecrübeli. Aday tarama, mülakat teknikleri ve iş teklifi süreçlerini yönetmiş, LinkedIn Recruiter araçlarına hakim aday.'
  }
];

export default function App() {
  const [requirements, setRequirements] = useState(TEMPLATES[0].text);
  const [files, setFiles] = useState([]);
  const [isDragging, setIsDragging] = useState(false);
  const [analyzing, setAnalyzing] = useState(false);
  const [results, setResults] = useState([]);
  const [currentFileAnalyzing, setCurrentFileAnalyzing] = useState('');
  const [progressText, setProgressText] = useState('');
  const [expandedCardId, setExpandedCardId] = useState(null);
  const [error, setError] = useState('');

  const fileInputRef = useRef(null);

  const handleTemplateClick = (text) => {
    setRequirements(text);
  };

  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = () => {
    setIsDragging(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    const droppedFiles = Array.from(e.dataTransfer.files);
    addPdfFiles(droppedFiles);
  };

  const handleFileChange = (e) => {
    const selectedFiles = Array.from(e.target.files);
    addPdfFiles(selectedFiles);
  };

  const addPdfFiles = (newFiles) => {
    const pdfs = newFiles.filter(file => file.type === 'application/pdf' || file.name.toLowerCase().endsWith('.pdf'));
    if (pdfs.length === 0) {
      setError('Lütfen sadece PDF formatında özgeçmiş yükleyin.');
      return;
    }
    setError('');
    
    setFiles(prev => {
      const existingNames = new Set(prev.map(f => f.name));
      const filtered = pdfs.filter(f => !existingNames.has(f.name));
      return [...prev, ...filtered];
    });
  };

  const removeFile = (indexToRemove) => {
    setFiles(prev => prev.filter((_, idx) => idx !== indexToRemove));
  };

  const clearAll = () => {
    setFiles([]);
    setResults([]);
    setError('');
    setExpandedCardId(null);
  };

  const analyzeCVs = async () => {
    if (!requirements.trim()) {
      setError('Lütfen ilan şartlarını girin.');
      return;
    }
    if (files.length === 0) {
      setError('Lütfen analiz için en az bir PDF CV yükleyin.');
      return;
    }

    setError('');
    setAnalyzing(true);
    setResults([]);
    setExpandedCardId(null);

    const newResults = [];

    for (let i = 0; i < files.length; i++) {
      const file = files[i];
      setCurrentFileAnalyzing(file.name);
      setProgressText(`İnceleniyor: ${i + 1}/${files.length} (${file.name})`);

      const formData = new FormData();
      formData.append('requirements', requirements);
      formData.append('file', file);

      try {
        const response = await fetch(`${API_BASE_URL}/api/analyze`, {
          method: 'POST',
          body: formData,
        });

        if (!response.ok) {
          const errData = await response.json();
          throw new Error(errData.detail || `Sunucu hatası: ${response.status}`);
        }

        const result = await response.json();
        const resultWithId = {
          ...result,
          id: `${file.name}-${Date.now()}`,
          fileName: file.name
        };

        newResults.push(resultWithId);
        setResults([...newResults].sort((a, b) => b.match_score - a.match_score));
      } catch (err) {
        console.error(err);
        setError(`"${file.name}" analizi başarısız: ${err.message}`);
      }
    }

    setAnalyzing(false);
    setCurrentFileAnalyzing('');
    setProgressText('');
    
    if (newResults.length > 0) {
      const sorted = [...newResults].sort((a, b) => b.match_score - a.match_score);
      setExpandedCardId(sorted[0].id);
    }
  };

  const getScoreColor = (score) => {
    if (score >= 70) return '#10b981';
    if (score >= 40) return '#f59e0b';
    return '#ef4444';
  };

  return (
    <div className="app-container">
      <nav className="top-nav">
        <div className="brand-section">
          <div className="brand-logo">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
              <polyline points="14 2 14 8 20 8" />
              <circle cx="12" cy="13" r="2" />
              <path d="M8 18c0-1.5 2-2 4-2s4 0.5 4 2" />
            </svg>
          </div>
          <span className="brand-name">AI CV Analyzer</span>
          <span className="brand-badge">SaaS Enterprise v1.0</span>
        </div>
        <div className="server-status">
          <div className="status-dot"></div>
          <span>API Connected</span>
        </div>
      </nav>

      <header className="dashboard-header">
        <h1 className="dashboard-title">CV & Candidate Matcher</h1>
        <p className="dashboard-desc">
          İş ilanınızın şartlarını girin ve adayların PDF özgeçmişlerini sisteme yükleyin. Yapay zeka adayları analiz edip, şirkete uygunluk oranlarına göre anında puanlasın ve sıralasın.
        </p>
      </header>

      <main className="app-content">
        <section className="panel">
          <h2 className="panel-title">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
              <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
              <polyline points="14 2 14 8 20 8" />
              <line x1="16" y1="13" x2="8" y2="13" />
              <line x1="16" y1="17" x2="8" y2="17" />
              <polyline points="10 9 9 9 8 9" />
            </svg>
            1. İlan Şartları
          </h2>

          <div className="form-group">
            <label className="form-label">Hazır Şablonlar</label>
            <div className="templates-grid-wrapper">
              <div className="templates-container">
                {TEMPLATES.map((tmpl, idx) => (
                  <button
                    key={idx}
                    type="button"
                    className={`template-btn ${requirements === tmpl.text ? 'active' : ''}`}
                    onClick={() => handleTemplateClick(tmpl.text)}
                    title={tmpl.name}
                  >
                    {tmpl.name}
                  </button>
                ))}
              </div>
            </div>
            
            <textarea
              className="textarea-requirements"
              value={requirements}
              onChange={(e) => setRequirements(e.target.value)}
              placeholder="Aradığınız özellikleri girin. Örneğin: En az 2 yıl Python bilen, FastAPI tecrübesi olan..."
            />
          </div>

          <h2 className="panel-title" style={{ marginTop: '2rem' }}>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
              <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
              <polyline points="17 8 12 3 7 8" />
              <line x1="12" y1="3" x2="12" y2="15" />
            </svg>
            2. CV Dosyaları (PDF)
          </h2>

          <div className="form-group">
            <div
              className={`upload-zone ${isDragging ? 'dragging' : ''}`}
              onDragOver={handleDragOver}
              onDragLeave={handleDragLeave}
              onDrop={handleDrop}
              onClick={() => fileInputRef.current?.click()}
            >
              <div className="upload-icon-wrapper">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                  <polyline points="14 2 14 8 20 8" />
                  <line x1="12" y1="18" x2="12" y2="12" />
                  <polyline points="9 15 12 12 15 15" />
                </svg>
              </div>
              <span className="upload-text-main">PDF Dosyalarını Sürükleyin</span>
              <span className="upload-text-sub">veya bilgisayarınızdan seçmek için tıklayın</span>
              
              <input
                ref={fileInputRef}
                type="file"
                multiple
                accept=".pdf"
                style={{ display: 'none' }}
                onChange={handleFileChange}
              />
            </div>

            {files.length > 0 && (
              <div className="file-list">
                {files.map((file, idx) => (
                  <div key={idx} className="file-item">
                    <div className="file-info">
                      <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                        <polyline points="14 2 14 8 20 8" />
                      </svg>
                      <span className="file-name" title={file.name}>{file.name}</span>
                    </div>
                    <button
                      type="button"
                      className="remove-file-btn"
                      onClick={(e) => {
                        e.stopPropagation();
                        removeFile(idx);
                      }}
                      title="Kaldır"
                    >
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                        <polyline points="3 6 5 6 21 6" />
                        <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2" />
                      </svg>
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>

          {error && (
            <div style={{ color: '#ef4444', fontSize: '0.8rem', marginBottom: '1rem', display: 'flex', gap: '0.4rem', alignItems: 'center' }}>
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
                <circle cx="12" cy="12" r="10" />
                <line x1="12" y1="8" x2="12" y2="12" />
                <line x1="12" y1="16" x2="12.01" y2="16" />
              </svg>
              <span>{error}</span>
            </div>
          )}

          <div style={{ display: 'flex', gap: '0.75rem' }}>
            <button
              className="btn-primary"
              onClick={analyzeCVs}
              disabled={analyzing || files.length === 0}
            >
              {analyzing ? (
                <>
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" style={{ animation: 'spin 1s linear infinite' }}>
                    <circle cx="12" cy="12" r="10" strokeDasharray="32" strokeDashoffset="8" />
                  </svg>
                  <span>Analiz Ediliyor...</span>
                </>
              ) : (
                <>
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <polygon points="5 3 19 12 5 21 5 3" />
                  </svg>
                  <span>Değerlendirmeyi Başlat ({files.length})</span>
                </>
              )}
            </button>
            
            {files.length > 0 && (
              <button
                type="button"
                className="btn-secondary"
                onClick={clearAll}
                disabled={analyzing}
              >
                Temizle
              </button>
            )}
          </div>
        </section>

        <section className="panel results-panel">
          <h2 className="panel-title">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
              <line x1="18" y1="20" x2="18" y2="10" />
              <line x1="12" y1="20" x2="12" y2="4" />
              <line x1="6" y1="20" x2="6" y2="14" />
            </svg>
            Analiz Sonuçları ve Eşleşme
          </h2>

          {!analyzing && results.length === 0 && (
            <div className="empty-state">
              <div className="empty-state-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z" />
                </svg>
              </div>
              <h3 className="empty-title">Değerlendirme Bekleniyor</h3>
              <p className="empty-desc">
                Sol panelden ilan gereksinimlerini belirleyip aday CV'lerini ekledikten sonra değerlendirme butonuna tıklayın.
              </p>
            </div>
          )}

          {analyzing && (
            <div className="loading-state">
              <div className="scanner-container">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
                  <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" />
                  <polyline points="14 2 14 8 20 8" />
                </svg>
                <div className="scan-line"></div>
              </div>
              <div className="loading-text">
                <span style={{ display: 'block', fontSize: '0.8rem', color: 'var(--text-secondary)', fontWeight: 'normal', marginBottom: '0.3rem' }}>
                  {progressText}
                </span>
                <span>Özgeçmiş Verileri Analiz Ediliyor...</span>
              </div>
              <div className="progress-bar-container">
                <div className="progress-bar-fill"></div>
              </div>
            </div>
          )}

          {results.length > 0 && (
            <div className="candidates-list">
              {results.map((candidate, idx) => {
                const isExpanded = expandedCardId === candidate.id;
                const scoreColor = getScoreColor(candidate.match_score);
                let statusClass = '';
                const statusUpper = (candidate.status || '').toUpperCase();
                if (statusUpper.includes('ONAY') || statusUpper.includes('APPROV')) {
                  statusClass = 'approved';
                } else if (statusUpper.includes('BEKLE') || statusUpper.includes('PEND')) {
                  statusClass = 'pending';
                } else if (statusUpper.includes('RED') || statusUpper.includes('REJECT')) {
                  statusClass = 'rejected';
                }
                
                return (
                  <div
                    key={candidate.id}
                    className={`candidate-card ${isExpanded ? 'active' : ''}`}
                    onClick={() => setExpandedCardId(isExpanded ? null : candidate.id)}
                  >
                    <div className="card-header">
                      <div className="candidate-basic">
                        <div className="rank-badge">#{String(idx + 1).padStart(2, '0')}</div>
                        <div className="name-section">
                          <span className="c-name">{candidate.candidate_name}</span>
                          <span className="c-file">{candidate.fileName}</span>
                        </div>
                      </div>

                      <div className="score-badge">
                        <span className={`status-indicator ${statusClass}`}>
                          {candidate.status}
                        </span>
                        
                        <div 
                          className="score-circle" 
                          style={{ 
                            color: scoreColor,
                            borderColor: `${scoreColor}40`
                          }}
                        >
                          {candidate.match_score}%
                        </div>
                      </div>
                    </div>

                    {isExpanded && (
                      <div className="card-details" onClick={(e) => e.stopPropagation()}>
                        <div className="detail-section">
                          <h4 className="detail-title">Özet Değerlendirme</h4>
                          <p className="detail-summary-text">{candidate.summary}</p>
                        </div>

                        <div className="detail-section">
                          <h4 className="detail-title">Eksik Beceriler / Teknolojiler</h4>
                          <div className="skills-tags">
                            {candidate.missing_skills && candidate.missing_skills.length > 0 ? (
                              candidate.missing_skills.map((skill, sIdx) => (
                                <span key={sIdx} className="skill-tag">
                                  {skill}
                                </span>
                              ))
                            ) : (
                              <span className="skill-tag none">Tüm ilan şartları tam uyumlu!</span>
                            )}
                          </div>
                        </div>
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          )}
        </section>
      </main>
      
      <style>{`
        @keyframes spin {
          to { transform: rotate(360deg); }
        }
      `}</style>
    </div>
  );
}
