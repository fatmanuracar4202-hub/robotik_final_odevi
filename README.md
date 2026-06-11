# [cite_start]Servis Robotu / Çoklu Görev QR Doğrulama [cite: 2]

[cite_start]Bu proje, KTÜN Robotiğe Giriş Dersi Final Uygulama Ödevi kapsamında geliştirilmiş bir servis robotu uygulamasıdır[cite: 1, 8]. [cite_start]ROS1 Noetic ve TurtleBot3 (Waffle) platformu kullanılarak kütüphane/kitabevi ortamında otonom devriye, çoklu hedef navigasyonu ve QR kod tabanlı görev doğrulaması gerçekleştirilmektedir[cite: 3, 6].

[cite_start]Robot öncelikle ortamı haritalandırmış, ardından `mission.yaml` dosyasından aldığı koordinatlara otonom olarak giderek hata yönetimli (zaman aşımı ve yeniden deneme mekanizmaları) görev akışını tamamlamıştır[cite: 10, 12, 72, 84, 85].

---

## [cite_start]🚀 Kurulum Adımları [cite: 123]

Projenin derlenmesi ve çalıştırılması için aşağıdaki adımları takip ediniz:

1. **Paketin Klonlanması:**
   Proje klasörünü (`robotik_final`) çalışma alanınızın içine yerleştirin:
   `~/catkin_ws/src/robotik_final`

2. **Gerekli Bağımlılıkların Kurulması:**
   Sistemin sorunsuz çalışması için navigasyon ve OpenCV araçlarının kurulu olduğundan emin olun:
   ```bash
   sudo apt-get update
   sudo apt-get install -y ros-noetic-navigation ros-noetic-turtlebot3-simulations python3-opencv

3. **Çalışma Alanının Derlenmesi:**

   cd ~/catkin_ws
   catkin_make
   source devel/setup.bash

4.  **Python Düğümlerine Çalıştırma Yetkisi Verilmesi:**
 
   chmod +x ~/catkin_ws/src/robotik_final/src/qr_reader.py
   chmod +x ~/catkin_ws/src/robotik_final/src/task_manager.py

## 🛠️ Çalıştırma Komutları

Sistemi tam otonom modda başlatmak için sırasıyla 4 farklı terminalde aşağıdaki komutları çalıştırınız:

**1. Simülasyon Ortamının Başlatılması:**
Kütüphane haritasını ve TurtleBot3'ü simülasyona yükler.
`bash
export TURTLEBOT3_MODEL=waffle
roslaunch robotik_final bookstore_turtlebot.launch
`

**2. Navigasyon ve Lokalizasyonun Başlatılması:**
AMCL lokalizasyonunu ve RViz arayüzünü devreye sokar. *(RViz açıldığında `2D Pose Estimate` aracı ile robotun başlangıç konumu harita üzerinde işaretlenmelidir).*
`bash
export TURTLEBOT3_MODEL=waffle
roslaunch robotik_final navigation.launch
`

**3. QR Okuyucu Kamera Düğümünün Başlatılması:**
Robot kamerasından gelen görüntüleri OpenCV ile işler ve QR kod tespiti yapar.
`bash
rosrun robotik_final qr_reader.py
`

**4. Görev Yöneticisinin (Task Manager) Başlatılması:**
Sistemin ana durum makinesini (State Machine) çalıştırarak otonom devriyeyi başlatır ve en sonunda raporu ekrana basar.
`bash
rosrun robotik_final task_manager.py
`

Kullanılan ROS Mimarisi (Topic, Service, Action)   

   /camera/rgb/image_raw (Topic): Robotun kamerasından alınan görsel veriyi taşır. qr_reader.py bu veriye abone (Subscriber) olarak çalışır.
   /qr_result (Topic): Kamera tarafından tespit edilen QR kod içeriğini metin (String) formatında yayınlar (Publisher). task_manager.py bu veriyi dinleyerek doğrulama işlemini yapar.
   /move_base (Action): task_manager.py, mission.yaml dosyasından okuduğu hedefleri (Goal) bu aksiyon sunucusuna gönderir. Robotun otonom hareket planlaması ve hedefe ulaşma takibi bu yapı üzerinden yönetilir.  
   /cmd_vel (Topic): Navigasyon sisteminin ürettiği hareket komutlarını robotun tekerleklerine iletir.

Demo Videosu

   Projenin otonom olarak çalıştığını; haritalama, lokalizasyon, çoklu hedefe navigasyon, QR doğrulama ve görev raporunun oluşturulması adımlarını gösteren demo videosuna aşağıdaki linkten ulaşabilirsiniz:
    [https://drive.google.com/file/d/1PC5rouBnJpqHZ5YKunt2OmO6gz_DpWBZ/view?usp=drive_link]



     Hazırlayan: [Fatma Nur Acar]

     Öğrenci No: [231202093]
