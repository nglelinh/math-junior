---
layout: thtt_article
title: "Bàn về lợi thế của phương pháp tọa độ"
slug: "11-ban-ve-loi-the-cua-phuong-phap-toa-do"
section: "Diễn đàn dạy và học toán"
author: "Nguyễn Mộng Hy (ĐHSP Tp HCM)"
issue: 260
month: "02"
year: 1999
magazine_pages: "19"
pages: "19"
lang: vi
permalink: /thtt/260/11-ban-ve-loi-the-cua-phuong-phap-toa-do/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Bài báo *"Một bài toán khá thú vị – Một phản thí dụ bất ngờ"* của tác giả Nguyễn Văn Ban (Tp. HCM) đăng trên báo *Toán học và Tuổi trẻ* số tháng 7/1998 đã gợi cho tôi về một bài toán đáng nhớ của những ngày còn là học sinh cấp 2. Thời đó, trong thời kỳ kháng chiến chống Pháp, chúng tôi có rất ít các tài liệu và sách giáo khoa về Toán. Những khi gặp các bài toán khó, chúng tôi thường đưa ra đố nhau hoặc trao đổi với nhau để hoàn chỉnh cách giải của một bài toán nào đó. Sau đây là bài toán mà lúc đó tất cả bạn bè của chúng tôi đều không giải được (với trình độ Toán của cấp 2):

*"Cho đường tròn tâm $O$ bán kính bằng $a$, có hai đường kính vuông góc với nhau là $AB$ và $CD$. Trên đoạn $CO$ lấy điểm $N$ và trên đoạn $OD$ lấy điểm $M$ sao cho $CN = OM$. Đường thẳng $AM$ cắt đường tròn tại $P$. Hỏi tam giác $ANP$ có vuông góc tại $N$ không?"*

Nếu cho độ dài $CN = OM$ bằng $0$ hoặc bằng $a$ thì ta thấy ngay là bài toán đúng. Sau khi làm mãi không ra, chúng tôi đã nghi ngờ về kết luận của bài toán và đã vẽ hình khá to và chính xác để kiểm tra thì thấy hình như bài toán vẫn đúng.

Sau này, được biết về phương pháp tọa độ và vận dụng phương pháp này để giải, tôi mới nhận ra là kết luận của bài toán không đúng. Sau đây là cách giải bài toán đó bằng phương pháp tọa độ:

Chọn hệ trục tọa độ Đề-các vuông góc $Oxy$ sao cho gốc $O$ trùng với tâm $O$ của đường tròn, trục $Ox$ trùng với tia $OB$, trục $Oy$ trùng với tia $OC$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-11-toa-do.svg' | relative_url }}" alt="Hệ trục tọa độ giải bài toán tam giác ANP">
  <figcaption>Chọn hệ trục tọa độ vuông góc $Oxy$ gắn với đường tròn tâm $O$ bán kính $a$</figcaption>
</figure>

Đặt $CN = OM = l$ với $0 \le l \le a$. Ta có tọa độ các điểm như sau: $O(0, 0),\; A(-a, 0),\; B(a, 0),\; C(0, a),\; D(0, -a),\; N(0, a - l),\; M(0, -l)$.

Hệ số góc $m$ của đường thẳng $AN$ là:
$$m = \frac{y_N - y_A}{x_N - x_A} = \frac{a - l}{a}.$$

Phương trình của đường thẳng $AM$ là:
$$\frac{x}{-a} + \frac{y}{-l} = 1 \iff lx + ay + al = 0.$$

Tọa độ các giao điểm của đường thẳng $AM$ và đường tròn tâm $O$ là các nghiệm của hệ phương trình:
$$\begin{cases} lx + ay + al = 0 & (1) \\ x^2 + y^2 = a^2 & (2) \end{cases}$$

Rút $x$ từ $(1)$ và thay vào $(2)$ ta có:
$$\frac{a^2(y + l)^2}{l^2} + y^2 = a^2 \iff \frac{a^2(y^2 + l^2 + 2ly)}{l^2} + y^2 - a^2 = 0$$
$$\iff (a^2 + l^2)y^2 + 2a^2 ly = 0 \iff y\left[(a^2 + l^2)y + 2a^2 l\right] = 0.$$

Ta có hai nghiệm $y_1 = 0,\; y_2 = -\dfrac{2a^2 l}{a^2 + l^2}$. Với $y_1 = 0$ ta tính được $x_1 = -a$. Đây chính là tọa độ $A(-a, 0)$. Với $y_2 = -\dfrac{2a^2 l}{a^2 + l^2}$ thay vào $(1)$ ta tính được:
$$x_2 = \frac{a(a^2 - l^2)}{a^2 + l^2}.$$

Ta có tọa độ điểm $P$ là $(x_2, y_2) = \left(\dfrac{a(a^2 - l^2)}{a^2 + l^2},\; -\dfrac{2a^2 l}{a^2 + l^2}\right) = (x_P, y_P)$.

Gọi $k$ là hệ số góc của đường thẳng $NP$ ta có:
$$k = \frac{y_N - y_P}{x_N - x_P} = \frac{(a - l)(a^2 + l^2) + 2a^2 l}{a(l^2 - a^2)}.$$

Tam giác $ANP$ vuông tại $N \iff AN \perp NP \iff k \cdot m = -1 \iff k = -\dfrac{1}{m}$.

Vậy:
$$AN \perp NP \iff \frac{(a - l)(a^2 + l^2) + 2a^2 l}{a(l^2 - a^2)} = -\frac{a}{a - l}$$
$$\iff (a - l)^2 \cdot l^2 = 0 \Rightarrow \left[\begin{array}{l} l = 0 \\ l = a. \end{array}\right.$$

Do đó tam giác $ANP$ vuông tại $N$ khi $N$ trùng với $C$ hoặc $N$ trùng với $O$. Các trường hợp khác tam giác $ANP$ không vuông tại $N$.

Thông qua thí dụ cụ thể trên đây, tôi muốn bạn đọc tự rút ra những lợi thế của việc dùng phương pháp tọa độ để giải một số bài toán hình học.
