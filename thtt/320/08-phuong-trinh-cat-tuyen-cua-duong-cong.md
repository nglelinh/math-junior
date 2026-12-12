---
layout: thtt_article
title: "Phương trình cát tuyến của đường cong"
slug: "08-phuong-trinh-cat-tuyen-cua-duong-cong"
section: "Phương pháp giải toán"
author: "Phạm Quốc Phong (GV THPT Hồng Lĩnh, Hà Tĩnh)"
issue: 320
month: "02"
year: 2004
magazine_pages: "tr. 12–13"
pages: "tr. 12–13"
lang: vi
permalink: /thtt/320/08-phuong-trinh-cat-tuyen-cua-duong-cong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Tiêu mục Phương pháp giải toán">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/portrait-pham-quoc-phong.webp' | relative_url }}" alt="Nhà giáo Phạm Quốc Phong">
  <figcaption>Nhà giáo Phạm Quốc Phong, sinh ngày 20.10.1951, quê quán: Đức Hòa, Đức Thọ, Hà Tĩnh. Cựu học sinh chuyên Toán khóa I, ĐHSP Vinh. Hiện nay là giáo viên Toán trường THPT Hồng Lĩnh, Hà Tĩnh. Là tác giả của một số bài báo đăng trên tạp chí TH&TT. Nhà giáo Phạm Quốc Phong tâm sự: <em>«Từ khi còn là học sinh cũng như bây giờ là thầy giáo Toán, tôi thấy rằng báo Toán học và Tuổi trẻ là không thể thiếu đối với người yêu toán học và dạy toán. Mỗi người đều thu hoạch được những điều bổ ích trên báo Toán và hãy làm cho báo Toán mãi mãi là niềm tự hào như chính bản thân nó».</em></figcaption>
</figure>

Bài toán viết phương trình (PT) đường thẳng được đưa vào từ lớp 9 và xuyên suốt chương trình toán THPT: trong đại số, hình giải tích, cho đến bài toán khảo sát hàm số. Bài viết này trình bày kĩ thuật viết phương trình cát tuyến của đường cong bằng cách viết PT đường thẳng qua 2 điểm nhưng không cần tìm tọa độ 2 điểm đó. THTT số 236 (2/1997) đã từng đề cập đến vấn đề này trong bài *"Phương pháp viết gián tiếp phương trình đường thẳng"*.

## Hệ phương trình đặc trưng và phương trình hệ quả

Cho đường cong $(\mathscr{C})$ có PT $y = f(x)$.

Đường thẳng $(\mathscr{D})$ cắt đường cong $(\mathscr{C})$ tại hai điểm phân biệt $A$ và $B$ được gọi là cát tuyến qua $A, B$ của đường cong ấy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/cat-tuyen-duong-cong.svg' | relative_url }}" alt="Đường cong (C): y = f(x) và cát tuyến (D) cắt tại A, B">
  <figcaption>Cát tuyến $(\mathscr{D})$ cắt đường cong $(\mathscr{C}): y = f(x)$ tại $A$ và $B$</figcaption>
</figure>

Khi đường thẳng $(\mathscr{D})$ cắt đường cong $(\mathscr{C}): y = f(x)$ tại các điểm $A, B$ có hoành độ thỏa mãn PT $g(x) = 0$, thì tọa độ của $A, B$ thỏa mãn hệ PT
$$(*) \quad \begin{cases} y = f(x) & (1) \\ g(x) = 0 & (2). \end{cases}$$

PT hệ quả của hệ PT $(*)$ có dạng
$$y = f(x) + Q(x)g(x)$$
trong đó $Q(x)$ là biểu thức của $x$ với hệ số bất định. Nếu ta chọn được $Q(x)$ sao cho $f(x) + Q(x)g(x) = ux + v$ (dạng nhị thức bậc nhất) thì tọa độ của $A, B$ đều thỏa mãn PT $y = ux + v$, đó chính là PT của cát tuyến cần tìm mà không cần tìm tọa độ của $A, B$.

Hệ $(*)$ được gọi là *hệ PT đặc trưng của cát tuyến*. PT (3) gọi là *PT hệ quả* của hệ PT đặc trưng.

Phương trình (1) được gọi là *phương trình tung độ*.

Phương trình (2) được gọi là *phương trình hoành độ*.

---

**Ví dụ 1.** *Viết PT đường thẳng $(\mathscr{D})$, biết rằng $(\mathscr{D})$ cắt parabol $(\mathscr{P}): y = x^2 + mx + 5m$ ($m$ là tham số) tại các điểm có hoành độ thỏa mãn PT $3x^2 + 7mx - \sqrt{3} = 0$.*

**Lời giải.** Tọa độ giao điểm $A, B$ của $(\mathscr{P})$ và $(\mathscr{D})$ là nghiệm của hệ
$$\begin{cases} y = x^2 + mx + 5m & (1) \\ 3x^2 + 7mx - \sqrt{3} = 0 & (2). \end{cases}$$

Đặt $y = x^2 + mx + 5m + Q(x)(3x^2 + 7mx - \sqrt{3})$.

Để triệt tiêu biểu thức chứa $x^2$ ta chọn $Q(x) = -\dfrac{1}{3}$ thì
$$y = \left(m - \frac{7}{3}m\right)x + 5m + \frac{\sqrt{3}}{3} \Leftrightarrow y = -\frac{4}{3}mx + 5m + \frac{\sqrt{3}}{3}. \qquad (3)$$

Ta thấy rằng PT (2) luôn có $2$ nghiệm phân biệt (do $ac < 0$), nên (3) là PT đường thẳng $(\mathscr{D})$ phải tìm.

*Chú ý:* Cát tuyến chỉ tồn tại khi hệ đặc trưng có nghiệm. Vì thế lập luận PT hoành độ có nghiệm là không thể thiếu.

---

**Ví dụ 2.** *Cho hàm số $y = \dfrac{13x - 9}{x^2 + 1}$ có đồ thị là $(\mathscr{C})$.*
*1. Viết PT nối các điểm cực đại, cực tiểu của hàm số.*
*2. Chứng minh $(\mathscr{C})$ có $3$ điểm uốn thẳng hàng.*

**Lời giải.** Tập xác định của hàm số là $\mathbb{R}$. Đặt $f(x) = \dfrac{13x - 9}{x^2 + 1}$ thì
$$f'(x) = \frac{13(x^2 + 1) - (13x - 9)2x}{(x^2 + 1)^2} = \frac{-13x^2 + 18x + 13}{(x^2 + 1)^2}.$$
Đặt $h(x) = 13x^2 - 18x - 13$.

1) Để ý PT $h(x) = 0$ có hai nghiệm trái dấu (do $ac < 0$) và cũng là 2 nghiệm của $f'(x)$ nên hàm số $f(x)$ có cực đại và cực tiểu.

Tọa độ các điểm cực trị là nghiệm của hệ:
$$\begin{cases} y = f(x) \\ f'(x) = 0 \end{cases} \Leftrightarrow \begin{cases} y = f(x) \\ h(x) = 0. \end{cases} \qquad (*)$$

Để vế phải của PT hệ quả
$$y = \frac{13x - 9 + P(x)(13x^2 - 18x - 13)}{x^2 + 1}$$
có dạng bậc nhất ta đặt $P(x) = ax + b$ và cần chọn $a, b$ để tử thức chia hết cho mẫu thức.
$$13ax^3 + (13b - 18a)x^2 + (13 - 13a - 18b)x - 9 - 13b = (x^2 + 1)(13ax + 13b - 18a) + (13 - 26a - 18b)x + (18a - 26b - 9).$$

Để đa thức dư bằng $0$ cần giải hệ PT
$$\begin{cases} -26a - 18b + 13 = 0 \\ 18a - 26b - 9 = 0 \end{cases}$$
được $a = \dfrac{1}{2}, \; b = 0$, thay vào đa thức thương được $y = \dfrac{13}{2}x - 9$, đây là PT đường thẳng nối điểm cực đại và điểm cực tiểu của hàm số.

2) Ta có:
$$f''(x) = \frac{2(13x^3 - 27x^2 - 39x + 9)}{(x^2 + 1)^3}.$$
Ta thấy $y'' = 0 \Leftrightarrow 13x^3 - 27x^2 - 39x + 9 = 0 \Leftrightarrow (x - 3)(13x^2 + 12x - 3) = 0 \Leftrightarrow x = 3;\; x = \dfrac{-6 \pm 5\sqrt{3}}{13} \ (3)$, suy ra $(\mathscr{C})$ có $3$ điểm uốn.

Tọa độ ba điểm uốn là nghiệm của hệ PT:
$$\begin{cases} y = f(x) \\ y'' = 0 \end{cases} \Leftrightarrow \begin{cases} y = \dfrac{13x - 9}{x^2 + 1} \\ 13x^3 - 27x^2 - 39x + 9 = 0. \end{cases}$$

PT hệ quả của hệ trên có dạng
$$y = \frac{13x - 9 + P(x)(13x^3 - 27x^2 - 39x + 9)}{x^2 + 1}.$$
Đặt $P(x) = b$, chia tử thức cho mẫu thức được
$$13bx^3 - 27bx^2 + (-39b + 13)x + 9b - 9 = (x^2 + 1)(13bx - 27b) + (-52b + 13)x + 36b - 9.$$

Cho đa thức dư bằng $0$, nghĩa là giải hệ PT
$$\begin{cases} -52b + 13 = 0 \\ 36b - 9 = 0 \end{cases}$$
được $b = \dfrac{1}{4}$. Thay vào đa thức thương được $y = \dfrac{13}{4}x - \dfrac{27}{4}$. Tọa độ 3 điểm uốn thỏa mãn PT đường thẳng này nên 3 điểm uốn thẳng hàng.

*(Kì sau đăng tiếp)*
