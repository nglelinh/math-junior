---
layout: thtt_article
title: "Hàm là gì?"
slug: "06-ham-la-gi"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "A. N. Khôn-mơ-gơ-rốp (Đỗ Long Vân dịch)"
issue: 64
month: "1–2"
year: 1972
magazine_pages: "12–16"
lang: vi
permalink: /thtt/64/06-ham-la-gi/
---

*Trích dịch từ tạp chí Cơ-van-tơ (Kvant), số 1–1970. Bài báo giải thích quan niệm tổng quát và hiện đại của khái niệm «hàm» trong toán học.*

## 1. Mở đầu

Không thể bắt đầu toán học bằng cách định nghĩa tất cả mọi từ ngữ mà ta dùng: muốn định nghĩa một khái niệm, bao giờ ta cũng phải dựa trên những khái niệm đã biết từ trước. Bởi vậy, ở nền tảng của toán học luôn có một số khái niệm cơ bản được giải thích thông qua các ví dụ cụ thể và cách sử dụng chúng. Trong toán học hiện đại, khái niệm **hàm** — hay đồng nghĩa với nó là **ánh xạ** — chính là một khái niệm cơ bản như thế.

### Ví dụ 1

Xét biểu thức

$$y = \sqrt{1 - x^2}. \tag{1}$$

Hệ thức $(1)$ tương đương với hệ điều kiện

$$x^2 \le 1, \qquad y \ge 0, \qquad x^2 + y^2 = 1. \tag{2}$$

Trên mặt phẳng tọa độ, các điểm $(x, y)$ thỏa mãn $(2)$ tạo thành nửa đường tròn đơn vị nằm phía trên trục hoành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-08-kolmogorov-hinh1.svg' | relative_url }}" alt="Hình 1 — Đồ thị hàm y = sqrt(1 - x^2) là nửa đường tròn đơn vị">
  <figcaption>Hình 1 — Đồ thị của hàm $y = \sqrt{1 - x^2}$ trên đoạn $-1 \le x \le 1$.</figcaption>
</figure>

Hàm $(1)$ xác định một ánh xạ từ tập hợp các số thực $x$ thỏa mãn

$$-1 \le x \le 1 \tag{3}$$

lên tập hợp các số thực $y$ thỏa mãn

$$0 \le y \le 1. \tag{4}$$

Ta thường viết phép tương ứng này dưới dạng mũi tên:

$$x \to \sqrt{1 - x^2}. \tag{5}$$

Với một số giá trị cụ thể của biến số, nếu ký hiệu hàm là $f$ thì ta có:

$$f(-1) = 0, \qquad f\left(-\frac{4}{5}\right) = \frac{3}{5}, \qquad f\left(\frac{3}{5}\right) = \frac{4}{5}, \qquad f(0) = 1. \tag{6}$$

Như vậy, để xác định một ánh xạ, cần chỉ rõ hai điều:

- **(a)** Tập hợp $E$ các đối tượng $x$ mà trên đó ánh xạ được xét (gọi là **miền xác định**);
- **(b)** Quy tắc cho tương ứng mỗi phần tử $x \in E$ với đúng một phần tử $y$ mà $x$ ánh xạ lên nó.

---

### Ví dụ 2

Hai cách cho khác nhau:

$$x \to \sqrt{x^2} \qquad \text{và} \qquad x \to \begin{cases} x & \text{nếu } x \ge 0, \\ -x & \text{nếu } x < 0 \end{cases}$$

đều xác định cùng một ánh xạ từ tập hợp các số thực $R$ lên tập hợp các số thực không âm $R_+$, đó là hàm giá trị tuyệt đối:

$$x \to \lvert x \rvert. \tag{7}$$

Khi đặt tên cho hàm, ta có thể viết hàm ở Ví dụ 1 là

$$f(x) = \sqrt{1 - x^2} \tag{8}$$

và hàm ở Ví dụ 2 là

$$f(x) = \lvert x \rvert. \tag{9}$$

Đồ thị của hàm $y = \lvert x \rvert$ là đường gấp khúc gồm hai tia phân giác của góc phần tư thứ nhất và thứ hai.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-09-kolmogorov-hinh2.svg' | relative_url }}" alt="Hình 2 — Đồ thị hàm y = |x|">
  <figcaption>Hình 2 — Đồ thị của hàm $y = \lvert x \rvert$ ánh xạ $R$ lên $R_+$.</figcaption>
</figure>

---

### Ví dụ 3

Khái niệm hàm không chỉ bó hẹp trong các tập hợp số. Xét bảng phân công trực nhật trong tháng 2 (gồm $28$ ngày) của bốn bạn **Pêchia**, **Kôlia**, **Xasa** và **Vôlôđia** luân phiên theo chu kỳ $4$ ngày:

| Ngày trong tháng 2 | Người trực nhật |
| --- | --- |
| $1, 5, 9, 13, 17, 21, 25$ | Pêchia |
| $2, 6, 10, 14, 18, 22, 26$ | Kôlia |
| $3, 7, 11, 15, 19, 23, 27$ | Xasa |
| $4, 8, 12, 16, 20, 24, 28$ | Vôlôđia |

Bảng trên cho ta một hàm (ánh xạ) từ tập hợp $E = \{1, 2, \ldots, 28\}$ (các ngày trong tháng 2) lên tập hợp $M = \{\text{Pêchia}, \text{Kôlia}, \text{Xasa}, \text{Vôlôđia}\}$.

---

## 2. Khái niệm chung về hàm

Một cách tổng quát, **hàm** $y = f(x)$ là một **ánh xạ** từ tập hợp $E$ (miền xác định) lên tập hợp $M$ (tập hợp giá trị), đặt tương ứng mỗi phần tử $x \in E$ với đúng một phần tử $y = f(x) \in M$.

Cần phân biệt hai cách nói:

- **Ánh xạ từ $E$ lên $M$** (toàn ánh): mọi phần tử của $M$ đều là ảnh của ít nhất một phần tử thuộc $E$.
- **Ánh xạ từ $E$ vào $M$**: ảnh $f(E)$ là một tập con của $M$; có thể tồn tại những phần tử trong $M$ không có phần tử nào của $E$ ánh xạ tới.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-10-kolmogorov-hinha.svg' | relative_url }}" alt="Hình a — Phân biệt ánh xạ lên M và ánh xạ vào M">
  <figcaption>Hình a — So sánh ánh xạ từ $E$ <em>lên</em> $M$ và ánh xạ từ $E$ <em>vào</em> $M$.</figcaption>
</figure>

### Ví dụ 4

Xét tập hợp chỉ gồm hai phần tử $M = \{A, B\}$. Có tất cả đúng $4$ hàm (ánh xạ) khác nhau từ $M$ **vào** chính nó, được liệt kê trong bảng sau:

| $x$ | $f_1(x)$ | $f_2(x)$ | $f_3(x)$ | $f_4(x)$ |
| --- | :---: | :---: | :---: | :---: |
| $A$ | $A$ | $B$ | $A$ | $B$ |
| $B$ | $A$ | $B$ | $B$ | $A$ |

Trong bốn hàm trên:

- $f_1$ và $f_2$ là các hàm hằng (ánh xạ $M$ **vào** $M$, không lên toàn bộ $M$);
- $f_3$ là **ánh xạ đồng nhất** (giữ nguyên mọi phần tử);
- $f_4$ là phép hoán vị đổi chỗ $A$ và $B$. Cả $f_3$ và $f_4$ đều là ánh xạ từ $M$ **lên** $M$.

Lưu ý rằng bản chất của một hàm không phụ thuộc vào chữ cái dùng để ký hiệu biến số. Chẳng hạn, các cách viết

$$x \xrightarrow{f} \sqrt{x}, \qquad \xi \xrightarrow{f} \sqrt{\xi}, \qquad y \xrightarrow{f} \sqrt{y}$$

đều chỉ cùng một hàm $f$ (lấy căn bậc hai số học trên $R_+$).

---

## 3. Hàm có ngược

Một hàm $f$ từ $E$ lên $M$ được gọi là **hàm có ngược** (hay ánh xạ đơn trị hai chiều giữa $E$ và $M$) nếu mỗi giá trị $y \in M$ chỉ được nhận **đúng một lần** — nghĩa là với hai phần tử khác nhau $x_1 \ne x_2$ trong $E$, ta luôn có $f(x_1) \ne f(x_2)$.

Quay lại các ví dụ trước:

- Trong Ví dụ 4, hai hàm $f_3$ và $f_4$ có ngược, còn $f_1$ và $f_2$ không có ngược.
- Các hàm trong Ví dụ 1 ($f(-4/5) = f(4/5) = 3/5$), Ví dụ 2 ($\lvert -x \rvert = \lvert x \rvert$) và Ví dụ 3 (mỗi bạn trực nhật $7$ ngày) đều **không** có ngược.

### Ví dụ 5

Xét hàm

$$f: x \mapsto -\sqrt{x}$$

ánh xạ tập hợp các số không âm $R_+$ ($x \ge 0$) lên tập hợp các số không dương $R_-$ ($y \le 0$). Mỗi $y \le 0$ ứng với đúng một $x = y^2 \ge 0$, do đó $f$ có hàm ngược là

$$g: y \mapsto y^2 \qquad (y \le 0).$$

Nếu viết cả hai hàm theo cùng một ký hiệu biến độc lập $x$:

$$f(x) = -\sqrt{x} \quad (x \ge 0), \qquad g(x) = x^2 \quad (x \le 0),$$

thì đồ thị của hai hàm $f$ và $g$ đối xứng với nhau qua đường phân giác thứ nhất $y = x$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-11-kolmogorov-hinh3.svg' | relative_url }}" alt="Hình 3 — Đồ thị hàm f(x) = -sqrt(x) và hàm ngược g(x) = x^2 (x <= 0)">
  <figcaption>Hình 3 — Đồ thị của $f(x) = -\sqrt{x}$ ($x \ge 0$) và hàm ngược $g(x) = x^2$ ($x \le 0$) đối xứng nhau qua đường thẳng $y = x$.</figcaption>
</figure>

---

### Ví dụ 6

Xét ánh xạ $f$ giữa tập hợp năm chữ cái $\{A, B, C, D, E\}$ và tập hợp năm chữ số $\{1, 2, 3, 4, 5\}$ cho bởi bảng:

| $x$ | $A$ | $B$ | $C$ | $D$ | $E$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| $f(x)$ | $3$ | $1$ | $2$ | $5$ | $4$ |

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-12-kolmogorov-hinh4a.svg' | relative_url }}" alt="Hình 4a — Sơ đồ mũi tên ánh xạ f từ {A,B,C,D,E} lên {1,2,3,4,5}">
  <figcaption>Hình 4a — Sơ đồ ánh xạ $f$: $A \mapsto 3,\ B \mapsto 1,\ C \mapsto 2,\ D \mapsto 5,\ E \mapsto 4$.</figcaption>
</figure>

Vì mỗi phần tử ở tập đích đều nhận đúng một mũi tên đi tới, ánh xạ $f$ có ánh xạ ngược $g$ được lập bằng cách đảo chiều tất cả các mũi tên:

| $y$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| $g(y)$ | $B$ | $C$ | $A$ | $E$ | $D$ |

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-13-kolmogorov-hinh4b.svg' | relative_url }}" alt="Hình 4b — Sơ đồ mũi tên ánh xạ ngược g từ {1,2,3,4,5} lên {A,B,C,D,E}">
  <figcaption>Hình 4b — Sơ đồ ánh xạ ngược $g$: $1 \mapsto B,\ 2 \mapsto C,\ 3 \mapsto A,\ 4 \mapsto E,\ 5 \mapsto D$.</figcaption>
</figure>

---

### Định nghĩa ánh xạ ngược $f^{-1}$

Nếu $f$ là một ánh xạ đơn trị hai chiều (song ánh) từ $E$ lên $M$, thì ánh xạ ngược của nó — ký hiệu là $f^{-1}$ — là ánh xạ từ $M$ lên $E$ sao cho:

$$f^{-1}(y) = x \iff f(x) = y.$$

Chẳng hạn, với $f(x) = x^3$ trên toàn trục số thực $R$, ta có hàm ngược $f^{-1}(x) = \sqrt[3]{x}$. Rõ ràng phép lấy ngược có tính đối hợp:

$$(f^{-1})^{-1} = f.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-14-kolmogorov-hinhb.svg' | relative_url }}" alt="Hình b — Quan hệ giữa ánh xạ f và ánh xạ ngược f^-1">
  <figcaption>Hình b — Quan hệ hai chiều giữa ánh xạ $f: E \to M$ và ánh xạ ngược $f^{-1}: M \to E$.</figcaption>
</figure>

---

### Ví dụ 7

Có những hàm trùng với chính hàm ngược của nó ($f^{-1} = f$, còn gọi là *hàm tự ngược*). Đồ thị của những hàm này tự đối xứng qua đường thẳng $y = x$. Dưới đây là ba ví dụ quen thuộc:

a) $f(x) = x$ (trên $R$);

b) $f(x) = \dfrac{1}{x}$ (với $x \ne 0$);

c) $f(x) = \dfrac{x}{x - 1}$ (với $x \ne 1$).

Thật vậy, với câu c), nếu đặt $y = \dfrac{x}{x - 1}$ thì $y(x - 1) = x \iff x(y - 1) = y \iff x = \dfrac{y}{y - 1}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-15-kolmogorov-hinh5.svg' | relative_url }}" alt="Hình 5 — Đồ thị hàm tự ngược f(x) = x/(x - 1) đối xứng qua y = x">
  <figcaption>Hình 5 — Đồ thị hàm $f(x) = \dfrac{x}{x - 1}$ tự đối xứng qua đường phân giác $y = x$.</figcaption>
</figure>

---

### Sơ đồ phân loại các lớp ánh xạ

Mối quan hệ bao hàm giữa các lớp ánh xạ từ tập hợp $E$ vào tập hợp $M$ được tóm tắt trong sơ đồ dưới đây:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/64/figures/fig-16-kolmogorov-sodo.svg' | relative_url }}" alt="Sơ đồ bao hàm giữa các lớp ánh xạ">
  <figcaption>Sơ đồ bao hàm các lớp ánh xạ: từ ánh xạ vào $M$, ánh xạ lên $M$, ánh xạ đơn trị hai chiều (song ánh) đến ánh xạ ngược $f^{-1}$.</figcaption>
</figure>

*(Chú thích của người dịch — N.D.: Trong thuật ngữ toán học hiện đại ở nước ta, «ánh xạ lên $M$» thường gọi là **toàn ánh**, «ánh xạ nhận mỗi giá trị nhiều nhất một lần» gọi là **đơn ánh**, và «ánh xạ đơn trị hai chiều từ $E$ lên $M$» gọi là **song ánh**.)*
