# 🏠 Emlak Fiyat Tahmin Sistemi (Django)

Bu proje, makine öğrenmesi modelleriyle konut fiyatlarını tahmin eden bir web uygulamasıdır.  
Kullanıcı arayüzü Django framework'üyle geliştirilmiş, model eğitimi ise Scikit-learn ve XGBoost kütüphaneleriyle yapılmıştır.

## 🚀 Özellikler
- Kullanıcının girdiği değişkenlerle (metrekare, oda sayısı, il/ilçe vb.) fiyat tahmini yapar.  
- Model dosyası `xgboost_model.pkl` olarak projede saklanır.  
- Basit ve kullanıcı dostu bir Django arayüzüne sahiptir.  

## 🧠 Kullanılan Teknolojiler
- Python  
- Django  
- Scikit-learn  
- XGBoost  
- Pandas / Numpy  
- HTML, CSS  

## Çalıştırma Adımları
1. Gerekli kütüphaneleri yükle:  
   ```bash
   pip install -r requirements.txt

## Geliştirici Notu
Bu proje, veri bilimi ve web geliştirme becerilerini birleştirmek amacıyla hazırlanmıştır.  
Makine öğrenmesi modelinin performansı artırılabilir; yeni verilerle yeniden eğitmeye uygundur.
