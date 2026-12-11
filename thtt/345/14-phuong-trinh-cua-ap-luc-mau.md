---
layout: thtt_article
title: "Phương trình của áp lực máu"
slug: "14-phuong-trinh-cua-ap-luc-mau"
section: "Toán học và Đời sống"
author: "Phan Thanh Quang (theo Michel Safar trong Dossier pour la science)"
issue: 345
month: "03"
year: 2006
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/345/14-phuong-trinh-cua-ap-luc-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/banner-toan-hoc-doi-song.webp' | relative_url }}" alt="Chuyên mục Toán học và Đời sống">
</figure>

Y học tưởng chừng ít gắn bó với toán học, nhưng thực tế ở mọi ngành khoa học — kể cả khoa học xã hội và nhân văn — tư duy toán học phổ thông và đặc biệt là Xác suất – Thống kê trong ngành Y đều đóng vai trò không thể thiếu. Dưới đây là một ví dụ về việc ứng dụng toán học vào nghiên cứu sự vận hành của máu trong huyết quản.

Khi máu lưu thông từ tim đi qua hệ mạch, áp lực máu giảm dần do ma sát với thành mạch. Giữa hai vị trí 1 và 2, lưu lượng máu $D$ tỉ lệ thuận với hiệu áp lực $P_2 - P_1$ và tỉ lệ nghịch với lực cản $R$:

$$D = \frac{P_2 - P_1}{R}.$$

Tại thời điểm tâm trương, máu đổ về tâm nhĩ phải khi đó hoàn toàn thư giãn (áp lực bằng $0$ vì không còn chứa máu), cho đến tận các mạch máu với áp lực trung bình kí hiệu là $PAM$ (*pression artérielle moyenne*). Thay $P_2 = PAM$ và $P_1 = P_{\text{tâm nhĩ phải}} = 0$ vào công thức trên, ta thu được:

$$PAM - P_{\text{tâm nhĩ phải}} = D \times R \implies PAM = D \times R.$$

Áp lực đẩy ($PP$) và áp lực trung bình ($PAM$) được tính theo áp lực máu lúc tim co bóp (tâm thu, kí hiệu $PAS$) và lúc tim thư giãn (tâm trương, kí hiệu $PAD$):

$$PP = PAS - PAD \qquad \text{và} \qquad PAM = \frac{2}{3}PAD + \frac{1}{3}PAS.$$

Các trọng số $\dfrac{2}{3}$ và $\dfrac{1}{3}$ phản ánh sự chênh lệch thời lượng giữa kì tâm trương (dài hơn) và kì tâm thu (ngắn hơn).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/ap-luc-mau-mach-mau.webp' | relative_url }}" alt="Áp lực của máu trong mạch máu">
  <figcaption>Áp lực của máu trong mạch máu</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/ap-luc-mau-do-thi.svg' | relative_url }}" alt="Đồ thị biểu diễn sự biến đổi của áp lực máu theo thời gian">
  <figcaption>Đồ thị biểu diễn sự biến đổi của áp lực máu theo thời gian</figcaption>
</figure>
