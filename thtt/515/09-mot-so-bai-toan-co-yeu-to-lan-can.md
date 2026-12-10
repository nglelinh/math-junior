---
layout: thtt_article
title: "Một số bài toán có yếu tố lân cận"
slug: "09-mot-so-bai-toan-co-yeu-to-lan-can"
section: "Bạn đọc tìm tòi"
author: "Vũ Đình Hòa (Hà Nội)"
issue: 515
month: 5
year: 2020
magazine_pages: "34–36"
lang: vi
permalink: /thtt/515/09-mot-so-bai-toan-co-yeu-to-lan-can/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Trong hình học tổ hợp, kỹ thuật lân cận thường dùng các ý tưởng: mở rộng hoặc thu hẹp biên, sử dụng biên của hình đã cho, và tìm các điểm đặc biệt. Dưới đây là ba bài toán tiêu biểu.

**Bài 1 (HSG Quốc gia 2018).** *Một nhà đầu tư có hai mảnh đất hình chữ nhật cùng kích thước $120\text{ m} \times 100\text{ m}$.*
*a) Trên mảnh đất thứ nhất, nhà đầu tư muốn xây một ngôi nhà có nền hình chữ nhật kích thước $25\text{ m} \times 35\text{ m}$ và xây bên ngoài $9$ bồn hoa hình tròn đường kính $5\text{ m}$. Chứng minh rằng dù xây trước $9$ bồn hoa ở đâu thì trên phần đất còn lại vẫn đủ xây ngôi nhà đó.*
*b) Trên mảnh đất thứ hai, nhà đầu tư muốn xây một hồ cá hình đa giác lồi sao cho từ một điểm bất kì trên phần đất còn lại có thể đi không quá $5\text{ m}$ thì đến bờ hồ. Chứng minh rằng chu vi hồ không nhỏ hơn $440 - 20\sqrt{2}\text{ m}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-09-h1.svg' | relative_url }}" alt="Hình 1: Chia hình chữ nhật 120m x 100m thành 10 hình chữ nhật 30m x 40m">
  <figcaption>Hình 1. Chia hình chữ nhật đã cho thành $10$ hình chữ nhật nhỏ</figcaption>
</figure>

*Chứng minh bài toán 1a).* Chia hình chữ nhật $120\text{ m} \times 100\text{ m}$ thành $10$ hình chữ nhật $30\text{ m} \times 40\text{ m}$ (Hình 1). Theo nguyên lí Dirichlet, dù $9$ bồn hoa đặt ở đâu, luôn tồn tại một hình chữ nhật $30\text{ m} \times 40\text{ m}$ không chứa tâm bồn hoa nào. Thu hẹp mỗi cạnh hình chữ nhật này vào $2{,}5\text{ m}$ ta được hình chữ nhật $25\text{ m} \times 35\text{ m}$ không có điểm chung nào với cả $9$ bồn hoa.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-09-h2.svg' | relative_url }}" alt="Hình 2: Xác định các điểm đặc biệt trên biên hồ cá">
  <figcaption>Hình 2. Xác định các điểm đặc biệt</figcaption>
</figure>

*Lời giải bài 1b).* Tồn tại $A', B', C', D'$ trên biên hồ cá cách $A, B, C, D$ một khoảng $\le 5\text{ m}$ (Hình 2). Chu vi hồ $\ge A'B' + B'C' + C'D' + D'A'$. Hạ các đường vuông góc xuống các cạnh $ABCD$, ta có $AA'_1 + AA'_2 \le \sqrt{2AA'^2} \le 5\sqrt{2}$. Tương tự cho $B', C', D'$, suy ra chu vi hồ $\ge (AB + BC + CD + DA) - 20\sqrt{2} = 440 - 20\sqrt{2}\text{ m}$.

**Bài 2 (IMO 1973).** *Một người lính cần kiểm tra sự hiện diện của mìn trong khu vực cỏ hình tam giác đều. Bán kính hoạt động của máy dò bằng một nửa độ cao $h$ của tam giác. Xuất phát từ một đỉnh tam giác, anh nên đi con đường ngắn nhất nào để hoàn thành nhiệm vụ?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-09-h3.svg' | relative_url }}" alt="Hình 3: Bài toán dò mìn trong tam giác đều">
  <figcaption>Hình 3. Xác định các điểm đặc biệt</figcaption>
</figure>

*Lời giải bài 2.* Giả sử xuất phát từ $A$, cần dò mìn tại $B$ rồi $C$, nên phải tới điểm $G$ trên $\left(B, \frac{h}{2}\right)$ rồi tới $H$ trên $\left(C, \frac{h}{2}\right)$ (Hình 3). Gọi $M$ là giao điểm phân giác $\widehat{ABC}$ với $\left(B, \frac{h}{2}\right)$, $d$ là tiếp tuyến tại $M$, $A'$ đối xứng $A$ qua $d$. Ta có $GA + GC = GA' + GC \ge CA'$, dấu bằng khi $G \equiv M$. Vậy đường ngắn nhất đi từ $A$ đến $M$, rồi dọc $MC$ cho tới khi gặp $\left(C, \frac{h}{2}\right)$.

**Bài 3 (IMO 1981, đề nghị của thầy Văn Như Cương).** *Bên trong hình vuông cạnh $100$ đặt một đường gấp khúc $L$ sao cho mọi điểm của hình vuông đều cách $L$ không lớn hơn $0{,}5$. Chứng minh trên $L$ có $2$ điểm mà khoảng cách giữa chúng $\le 1$, nhưng khoảng cách dọc theo $L$ giữa chúng $\ge 198$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/515/figures/fig-09-h4.svg' | relative_url }}" alt="Hình 4: Đường gấp khúc L trong hình vuông">
  <figcaption>Hình 4. Sử dụng yếu tố có tính chất tôpô</figcaption>
</figure>

*Lời giải bài 3.* Đi từ đầu mút $s$ đến đầu mút $t$ của $L$, ta lần lượt qua các điểm $A', B', D'$ gần $A, B, D$ một khoảng $\le 0{,}5$ (Hình 4). Giả sử thứ tự dọc theo $L$ là $s, A', B', D', t$. Khoảng cách dọc $L$ từ $A'$ đến $B'$ và từ $B'$ đến $D'$ đều $\ge 100 - 1 = 99$. Gọi $M_1, M_2$ là tập điểm trên $AD$ cách đoạn $sB'$ và đoạn $B't$ của $L$ không quá $0{,}5$. Do $AD = M_1 \cup M_2$ liên thông và $M_1, M_2$ đóng, tồn tại $P \in M_1 \cap M_2$. Lấy $F \in sB', \; G \in B't$ sao cho $PF \le 0{,}5, \; PG \le 0{,}5$. Khi đó $FG \le 1$ và khoảng cách dọc $L$ giữa $F, G$ không nhỏ hơn $A'B' + B'D' \ge 198$.
