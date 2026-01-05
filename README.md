#Otonom Oda Bazlı Temizlik Robotu

##Proje Açıklaması
Bu proje, ROS (Noetic) ve Gazebo kullanılarak geliştirilmiş otonom bir elektrik süpürgesi robotunu uygular.
Robot, önceden tanımlanmış hedef noktaları (waypoint) kullanarak odalar arasında gezinir, her odayı QR kodları ile doğrular ve oda içinde temizlik görevlerini gerçekleştirir.

##Özellikler
move_base kullanarak otonom navigasyon
QR kodları ile oda giriş doğrulaması
Her oda için waypoint tabanlı temizlik
Gazebo’da TurtleBot3 ev (house) ortamında simülasyon

##Kullanılan Paketler
robotg_cleaner
turtlebot3_gazebo
move_base
actionlib
OpenCV (QR kod algılama)

##Çalıştırma
roslaunch robotg_cleaner sim.launch
roslaunch robotg_cleaner nav.launch
roslaunch robotg_cleaner task_manager.launch

