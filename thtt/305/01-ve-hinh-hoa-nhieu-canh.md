---
layout: thtt_article
title: "Vẽ hình hoa nhiều cánh"
slug: "01-ve-hinh-hoa-nhieu-canh"
section: "Bìa 2"
author: "Trần Đình Viện (Hà Nội)"
issue: 305
month: "11"
year: 2002
magazine_pages: "Bìa 2, tiếp tr. 8"
pages: "Bìa 2, 8"
lang: vi
permalink: /thtt/305/01-ve-hinh-hoa-nhieu-canh/
---

Để vẽ những đường cong như parabol, elip hoặc hypebol... ta phải xác định tọa độ một số điểm thuộc đường cong ấy rồi nối lại. Số điểm càng nhiều, hình vẽ càng chính xác. Nếu chỉ thực hiện bằng tay, chúng ta gặp nhiều khó khăn mà hình vẽ thiếu chính xác.

Máy vi tính sẽ giúp chúng ta nhanh chóng xác định được hình dạng của đường cong khi biết phương trình của đường cong đó, với độ chính xác tùy ý. Ngoài ra khi vẽ hình máy còn giúp ta thực hiện một số chức năng sau:

- Thấy rõ một số đặc điểm của đường cong.
- Từ 1 hình đơn giản máy giúp ta thực hiện các phép biến hình như các phép đồng dạng, tịnh tiến, đối xứng trục, đối xứng tâm, phép quay... rồi kết hợp lại thành các hình phức tạp hơn.
- Sáng tạo thêm các đường cong mới.

Chúng tôi sẽ lần lượt giới thiệu một số đường cong được vẽ bằng máy vi tính, trước hết là:

## Hình hoa nhiều cánh

### 1. Phương trình

Trong mặt phẳng tọa độ Đề-các vuông góc $Oxy$, cho đường cong $\mathscr{H}$ gồm các điểm $M(x, y)$ thỏa mãn phương trình tham số:
$$(1) \begin{cases} x = a \cdot \sin(mt) \cdot \cos t \\ y = a \cdot \sin(mt) \cdot \sin t \end{cases}$$
trong đó $t$ là tham số, $a, m$ là các hằng số: $m \in \mathbb{N}$, $m \ge 2$, biểu thị về số cánh hoa, còn $a \in \mathbb{R}^+$ chỉ kích thước của $\mathscr{H}$.

Để mô tả các đặc điểm của $\mathscr{H}$, ta gọi $(O)$ là vòng tròn lượng giác tâm $O$ với bán kính $OA_0 = a$.

Gọi $A_1, A_2, \dots, A_{2m-1}, A_{2m} \equiv A_0$ là các điểm cuối của các bán kính tính ngược chiều kim đồng hồ: $\widehat{A_0 O A_i} = \dfrac{\pi i}{m}$ $(i = 1, 2, \dots, 2m)$. Kí hiệu $Q_i$ $(i = 1, 2, \dots, 2m)$ là các hình quạt tròn tạo thành từ các cặp bán kính $OA_{i-1}, OA_i$ và cung $\wideparen{A_{i-1} A_i}$ của vòng tròn $(O)$.

Sau đây là một số tính chất của $\mathscr{H}$ mà bạn đọc dễ dàng chứng minh được với kiến thức toán trong chương trình THPT.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-01-hoa-nhieu-canh.svg' | relative_url }}" alt="Hình hoa nhiều cánh với m = 2, 3, 5, 7, 9, 4, 6, 8">
  <figcaption>Minh họa 1 cánh hoa nội tiếp hình quạt tròn và các hình hoa nhiều cánh ứng với $m = 2, 3, 5, 7, 9, 4, 6, 8$.</figcaption>
</figure>

### 2. Vẽ hình 1 cánh hoa

Khi cho $t$ chạy trong $\left[0, \dfrac{\pi}{m}\right]$ thì các điểm $M(x, y)$ thỏa mãn phương trình $(1)$ vẽ nên đường cong $\mathscr{H}_1$ có dạng 1 cánh hoa *"nội tiếp trong hình quạt tròn $Q_1$"*, nghĩa là đường cong $\mathscr{H}_1$ tiếp xúc với $OA_0$ và $OA_1$ tại điểm $O$, tiếp xúc với cung $\wideparen{A_0 A_1}$ tại điểm
$$I\left(a\cos\frac{\pi}{2m},\; a\sin\frac{\pi}{2m}\right)$$
với $I$ là điểm chính giữa của cung $\wideparen{A_0 A_1}$.

Đường cong $\mathscr{H}_1$ nhận $OI$ làm trục đối xứng.

Diện tích hình $\mathscr{H}_1$ bằng nửa diện tích hình quạt tròn $Q_1$.

### 3. Vẽ hình hoa nhiều cánh

*(Tiếp bìa 2, trang 8)*

Từ hình 1 cánh hoa $\mathscr{H}_1$ thực hiện liên tiếp các phép quay tâm $O$, góc quay $\pi + \dfrac{\pi}{m}$ (hoặc $\dfrac{\pi}{m} - \pi$) ta được hình hoa nhiều cánh $\mathscr{H}$. Có thể thay thế các phép quay trên bằng phép đối xứng lần lượt qua các trục $OD_i$ mà $OD_i \perp OA_i$ $(i = 1, 2, \dots, 2m)$.

- Với $m$ chẵn thì các hàm $x(t), y(t)$ đều có chu kì $t_0 = 2\pi$, hình $\mathscr{H}$ có $2m$ cánh hoa, mỗi cánh hoa nội tiếp trong một hình quạt tròn $Q_i$ $(i = 1, 2, 3, \dots, 2m)$.
- Với $m$ lẻ thì các hàm $x(t), y(t)$ đều có chu kì $t_0 = \pi$, hình $\mathscr{H}$ có $m$ cánh hoa, mỗi cánh hoa nội tiếp trong một hình quạt tròn $Q_j$ $(j = 1, 3, 5, \dots, 2m - 1)$.
