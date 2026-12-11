---
layout: thtt_article
title: "Phương trình tự học"
slug: "07-phuong-trinh-tu-hoc"
section: "Toán học và đời sống"
author: "Phan Đức Thành"
issue: 105
month: "11–12"
year: 1978
magazine_pages: "15–16"
lang: vi
permalink: /thtt/105/07-phuong-trinh-tu-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/105/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và đời sống">
  <figcaption>Tiêu đề chuyên mục Toán học và đời sống (THTT Số 105, tr. 15)</figcaption>
</figure>

Trong quá trình học tập và rèn luyện ở nhà trường, người học sinh luôn luôn tiếp nhận những tác động từ môi trường xung quanh, bao gồm cả các nhân tố tích cực lẫn các nhân tố tiêu cực cần loại bỏ.

Bài này giới thiệu *phương trình tự học*, biểu diễn động thái của quá trình mà người học sinh có được thói quen tiếp thu toàn bộ những tác động nhất định của môi trường bên ngoài.

## 1. Thiết lập phương trình tự học

Gọi $u_{n+1}$ là số đo khả năng khách quan sự tiếp thu của người học sinh trước một tác động nào đó của môi trường bên ngoài sau $n + 1$ lần gặp lại. $u_{n+1}$ được biểu thị bằng một tỉ lệ phần trăm, nên ta luôn luôn có:

$$0 \le u_{n+1} \le 1.$$

- $u_{n+1} \to 1$ khi khả năng tiếp thu của người học sinh là «chắc chắn» hay «hầu như chắc chắn» trong suốt quá trình học tập.
- $u_{n+1} \to 0$ khi khả năng tiếp thu của người học sinh rất yếu.

Qua thực tiễn người ta nhận thấy rằng $u_{n+1}$ phụ thuộc vào những tiếp thu trước đó của người học sinh. Khả năng tiếp thu của người học sinh sau tác động thứ $n$ càng lớn thì $u_{n+1}$ càng lớn, đồng thời khi tính gần đúng có thể xem sự phụ thuộc này là tuyến tính. Từ đó ta có phương trình:

$$u_{n+1} = a + m u_n \tag{1}$$

trong đó $a$ và $m$ là các hằng số $\ge 0$ mà ý nghĩa của nó ta sẽ đề cập đến ở sau này.

Phương trình (1) biểu diễn động thái của quá trình mà người học sinh có được thói quen tiếp thu toàn bộ những tác động nhất định của môi trường bên ngoài. Ta gọi (1) là *phương trình tự học* của học sinh.

Bây giờ ta viết (1) dưới dạng khác. Đặt $m = 1 - a - b$ ($b \ge 0$). Do $m \ge 0$ nên $a + b \le 1$. Khi đó:

$$u_{n+1} = a + (1 - a - b)u_n = u_n + a(1 - u_n) - b u_n. \tag{2}$$

Vậy

$$u_{n+1} - u_n = a(1 - u_n) - b u_n. \tag{3}$$

Phương trình (3) chỉ rõ «sự tiến bộ» trong quá trình «tự học» của người học sinh vì vế trái được thể hiện bởi hiệu $u_{n+1} - u_n$.

Ta viết vế phải của (3) dưới dạng

$$a(1 - u_n) + b(0 - u_n).$$

Số hạng $(1 - u_n)$ biểu thị sự tiến bộ cao nhất có thể có vì kết quả tốt nhất đạt được khi $u_{n+1} = 1$. Số hạng $(0 - u_n)$ biểu thị sự tiến bộ thấp nhất có thể vì kết quả xấu nhất đạt được khi $u_{n+1} = 0$.

Hệ số $a$ tương ứng với số hạng $(1 - u_n)$ đặc trưng cho cường độ tác động của những nhân tố tích cực. Hệ số $b$ tương ứng với số hạng $-u_n$ đặc trưng cho cường độ tác động của những nhân tố tiêu cực.

## 2. Giải phương trình tự học

Trước hết ta nhận thấy rằng tồn tại một trạng thái cân bằng $\widehat{u}$. Đó là trạng thái mà

$$u_{n+1} = u_n = \widehat{u}$$

làm cho khả năng tiếp thu cố định ở mức không đổi trong cả quá trình học tập. Lúc này ta có

$$\widehat{u} = a + (1 - a - b)\widehat{u}.$$

Từ đó suy ra nếu $a + b \ne 0$ thì

$$\widehat{u} = \frac{a}{a + b}. \tag{4}$$

Hiệu

$$\overline{u_n} = u_n - \widehat{u} \tag{5}$$

đặc trưng cho độ lệch sự tiếp thu so với trạng thái cân bằng.

Từ (2), (3), (4), (5) ta đi đến phương trình

$$\overline{u_{n+1}} = (1 - a - b)\,\overline{u_n}. \tag{6}$$

Bằng quy nạp ta suy ra nghiệm của phương trình (6) là

$$\overline{u_{n+1}} = (1 - a - b)^{n+1}\,\overline{u_0} \tag{7}$$

trong đó $u_0$ là khả năng tiếp thu lúc ban đầu.

## 3. Những kết luận rút ra từ phương trình tự học

Từ (7) ta đi đến **Mệnh đề**:

Nếu $0 < 1 - a - b < 1$ (tức là nếu $0 < a + b < 1$) thì $\overline{u_{n+1}} \to 0$, hay

$$u_{n+1} \to \frac{a}{a + b}. \tag{8}$$

Điều này có nghĩa là: *Trong suốt quá trình học tập lâu dài số đo khả năng tiếp thu của người học sinh dẫn đến một giới hạn bằng tỷ số giữa cường độ tác động tích cực ($a$) và tổng các cường độ của tác động tích cực và tiêu cực ($a + b$).*

Từ mệnh đề trên ta suy ra:

- **Hệ quả 1.** Nếu $a \ne 0,\; b = 0$ thì $u_{n+1} \to 1$. Điều đó có nghĩa là: *nếu đối với người học sinh luôn luôn được những nhân tố tích cực tác động vào thì khả năng tiếp thu hầu như chắc chắn.*
- **Hệ quả 2.** Nếu $a = 0,\; b \ne 0$ thì $u_{n+1} \to 0$. Điều đó có nghĩa là: *nếu đối với người học sinh chỉ có những nhân tố tiêu cực tác động vào thì khả năng tiếp thu sẽ rất kém.*
- **Hệ quả 3.** Nếu $a = b \ne 0$ thì $u_{n+1} \to \dfrac{1}{2}$. Điều đó có nghĩa là: *nếu những nhân tố tích cực và tiêu cực cùng một cường độ như nhau tác động vào người học sinh thì khả năng tiếp thu của người học sinh ở trạng thái bấp bênh (không phân biệt rõ đúng, sai...).*

**Chú ý.**

1. Từ công thức (8) ta nhận thấy rằng khả năng tiếp thu của người học sinh chỉ phụ thuộc vào tỉ số $r = a/b$ của các cường độ tác động tích cực và tiêu cực. Thật vậy:

$$u_{n+1} \to \frac{a}{a + b} = \frac{r}{r + 1}. \tag{9}$$

2. Từ (9) ta có thể xác định được tỉ lệ $r$ để suốt quá trình học tập khả năng tiếp thu của người học sinh đạt tới một tỉ lệ $z$ định trước ($0 < z < 1$). Muốn vậy ta giải phương trình:

$$\frac{r}{r + 1} = z. \tag{10}$$

Từ (10) ta nhận thấy rằng muốn cho khả năng tiếp thu khá cao, tức là muốn $z$ gần bằng $1$ thì giá trị $r$ phải rất lớn.

Với $b > 0$ cố định, có thể đạt được điều mong muốn đó bằng cách tăng $a$ lên khá nhiều. Điều đó có nghĩa là: *phải tăng cường những nhân tố tích cực tác động vào người học sinh.*

Nhưng cũng có thể đạt được mong muốn ngay khi $a$ chưa nhiều, bằng cách cho $b \to 0$. Điều đó có nghĩa là: *phải loại trừ (xóa bỏ) những nhân tố tiêu cực tác động trong quá trình học tập của người học sinh.*
