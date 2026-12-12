---
layout: thtt_article
title: "Giá trị lớn nhất và giá trị nhỏ nhất của hàm chứa giá trị tuyệt đối có tham số"
slug: "gtln-gtnn-ham-gia-tri-tuyet-doi-chua-tham-so"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Thanh Hải (GV THPT Triệu Sơn 4, Thanh Hóa)"
issue: 567
month: 9
year: 2024
magazine_pages: "16–20, 23"
pages: "16–20, 23"
lang: vi
permalink: /thtt/567/gtln-gtnn-ham-gia-tri-tuyet-doi-chua-tham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Chương trình giáo dục THPT 2018, những bài toán có tính vận dụng vào thực tiễn luôn được quan tâm hàng đầu, bài toán giá trị lớn nhất, giá trị nhỏ nhất của hàm số là một trong những bài toán có tính ứng dụng thực tiễn cao. Ở bài viết này chúng tôi xin giới thiệu tới bạn đọc bài toán tìm $\min, \max$ của hàm số chứa dấu giá trị tuyệt đối, có tham số. Hy vọng qua bài viết, chúng ta có thể ít nhiều trang bị thêm cho mình những kiến thức cần thiết để phát triển thêm các dạng toán $\min, \max$ mới hoặc giải các bài toán tương tự, cũng như xử lí được một số bài toán thực tiễn.

Trước tiên chúng ta nhắc lại khái niệm về giá trị lớn nhất, giá trị nhỏ nhất của hàm số.

*Cho hàm số $y = f(x)$ xác định trên tập $D$.*
- Số $M$ được gọi là **giá trị lớn nhất** của hàm số $y = f(x)$ trên tập $D$ nếu $f(x) \le M$ với mọi $x \in D$ và tồn tại $x_0 \in D$ sao cho $f(x_0) = M$. Kí hiệu: $M = \max\limits_{x \in D} f(x)$ hoặc $M = \max\limits_{D} f(x)$.
- Số $m$ được gọi là **giá trị nhỏ nhất** của hàm số $y = f(x)$ trên tập $D$ nếu $f(x) \ge m$ với mọi $x \in D$ và tồn tại $x_0 \in D$ sao cho $f(x_0) = m$. Kí hiệu: $m = \min\limits_{x \in D} f(x)$ hoặc $m = \min\limits_{D} f(x)$.

Phần dưới đây là một số thí dụ minh họa.

---

**Thí dụ 1.** *Cho hàm số $f(x) = |x^2 + (m+3)x + 3m + 7| - x$ với $m$ là tham số. Tìm tất cả các giá trị của $m$ để $\min f(x) = 10$.*

**Lời giải.** Viết lại: $f(x) = |(x+3)(x+m) + 7| - x$. Nhận thấy $f(-3) = 10$. Mặt khác theo đề bài $\min f(x) = 10$, suy ra $x = -3$ là điểm tới hạn của hàm số $f(x)$.
- **TH1:** $x = -3$ là nghiệm của $(x+3)(x+m) + 7 = 0$, không có giá trị $m$ nào thỏa mãn.
- **TH2:** $x = -3$ là nghiệm của $f'(x) = 0$. Ta có:
  $$f(x) = \begin{cases} f_1(x) & \text{khi } x^2 + (m+3)x + 3m + 7 \ge 0 \\ f_2(x) & \text{khi } x^2 + (m+3)x + 3m + 7 < 0 \end{cases}$$
  với $f_1(x) = x^2 + (m+2)x + 3m + 7$; $f_2(x) = -x^2 - (m+4)x - 3m - 7$.
  - Nếu $x = -3$ là nghiệm của $f_1'(x) = 0 \Rightarrow m = 4$. Với $m = 4 \Rightarrow f(x) = |x^2 + 7x + 19| - x \Rightarrow f(x) = x^2 + 6x + 19 = (x+3)^2 + 10 \ge 10$.
  - Nếu $x = -3$ là nghiệm của $f_2'(x) = 0 \Rightarrow m = 2$. Với $m = 2 \Rightarrow f(x) = |x^2 + 5x + 13| - x \Rightarrow f(x) = x^2 + 4x + 13 = (x+2)^2 + 9 \ge 9$ (không thỏa mãn).

*Kết luận:* $m = 4$.

---

**Thí dụ 2.** *Cho hàm số $f(x) = |x^2 - 2x + m| - 3x$, với $m$ là tham số. Tìm tất cả các giá trị của $m$ để $\min f(x) = -9$.*

**Lời giải.** Yêu cầu bài toán tương đương với tìm $m$ để $\begin{cases} f(x) \ge -9, \; \forall x \in \mathbb{R} \\ \exists x_0, \; f(x_0) = -9. \end{cases}$

Suy ra $|x^2 - 2x + m| - 3x \ge -9, \; \forall x \in \mathbb{R} \Leftrightarrow |x^2 - 2x + m| \ge 3x - 9, \; \forall x \in \mathbb{R}$.
- **TH1:** Nếu $x^2 - 2x + m \ge 0, \; \forall x \in \mathbb{R} \Leftrightarrow 1 - m \le 0 \Leftrightarrow m \ge 1$ $(*)$.
  Khi đó $|x^2 - 2x + m| \ge 3x - 9, \; \forall x \in \mathbb{R} \Leftrightarrow x^2 - 5x + m + 9 \ge 0, \; \forall x \in \mathbb{R} \Leftrightarrow 25 - 4m - 36 \le 0 \Leftrightarrow m \ge -\dfrac{11}{4}$.
  Để tồn tại $x_0$ sao cho $f(x_0) = \min f(x)$ nên $m = -\dfrac{11}{4}$, tuy nhiên giá trị này bị loại do $(*)$.
- **TH2:** Nếu $m < 1$, khi đó $x^2 - 2x + m = 0$ có hai nghiệm phân biệt $x_1, x_2$. Vẽ đồ thị hàm số $y = |x^2 - 2x + m|$ và đường thẳng $\Delta: y = 3x - 9$ ta nhận thấy: $\min f(x) = -9$ khi chỉ khi đồ thị hàm số $y = |x^2 - 2x + m|$ đi qua điểm $A(3; 0)$, từ đây tìm được $m = -3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-04-1.svg' | relative_url }}" alt="Đồ thị hàm số y = |x^2 - 2x + m| và đường thẳng Δ: y = 3x - 9 đi qua A(3;0)">
  <figcaption>Minh họa Thí dụ 2: Đồ thị $y = |x^2 - 2x + m|$ và đường thẳng $\Delta: y = 3x - 9$</figcaption>
</figure>

*Kết luận:* $m = -3$.

---

**Thí dụ 3.** *Cho hàm số $f(x) = |x^2 - 2023x - 2024| + (m-5)x$ với $m$ là tham số. Giá trị nhỏ nhất của hàm số $f(x)$ đạt giá trị lớn nhất là bao nhiêu?*

**Lời giải.** Dễ thấy $f(x)$ liên tục trên $\mathbb{R}$ và $\lim\limits_{x\to -\infty} f(x) = +\infty$, $\lim\limits_{x\to +\infty} f(x) = +\infty$ nên tồn tại $\min f(x)$ với mọi $m$.
Do phương trình $x^2 - 2023x - 2024 = 0$ có hai nghiệm $x_1, x_2$ trái dấu, giả sử $x_1 < 0 < x_2$. Xét các trường hợp:
- **TH1:** $m - 5 > 0$. Ta có $\min f(x) \le f(x_1) = (m-5)x_1 < 0$.
- **TH2:** $m - 5 = 0$. Ta có $f(x) = |x^2 - 2023x - 2024|$ có $\min f(x) = 0$ tại $x \in \{x_1; x_2\}$.
- **TH3:** $m - 5 < 0$. Ta có $\min f(x) \le f(x_2) = (m-5)x_2 < 0$.

*Kết luận:* Giá trị nhỏ nhất của hàm số $f(x)$ đạt giá trị lớn nhất là $0$ ứng với $m = 5$.

---

**Thí dụ 4.** *Cho hàm số $f(x) = |x^2 - 2mx - 4| - |x - m| - |x - m + 2|$ với $m$ là tham số. Tìm tất cả các giá trị của $m$ để $\min f(x) = -2$.*

**Lời giải.** Nhận thấy $x^2 - 2mx - 4 = 0$ luôn có 2 nghiệm phân biệt, gọi $\alpha$ là một nghiệm của phương trình đó. Ta có:
$$f(\alpha) = -|\alpha - m| - |\alpha - m + 2| \le -|\alpha - m - (\alpha - m + 2)| = -2 \quad (*).$$
Do $\min f(x) = -2$, nên từ $(*)$ suy ra $f(\alpha) = -2$. Đẳng thức ở $(*)$ xảy ra khi $\alpha \in [m-2; m]$, tức là phương trình $x^2 - 2mx - 4 = 0$ có nghiệm thuộc $[m-2; m]$.

Ta có $x^2 - 2mx - 4 = 0 \Leftrightarrow \left[\begin{aligned} x &= m + \sqrt{m^2+4} > m \\ x &= m - \sqrt{m^2+4}. \end{aligned}\right.$

Suy ra $m - 2 \le m - \sqrt{m^2+4} \le m \Leftrightarrow m = 0$.
Thử lại với $m = 0 \Rightarrow f(x) = |x^2 - 4| - |x| - |x+2|$, có $f(2) = -6 < -2 = \min f(x)$ (vô lí).

*Kết luận:* $m \in \varnothing$.

---

**Thí dụ 5.** *Cho hàm số $f(x) = |x^2 - 2mx - 1| - |x - n - 2| - |x - n + 3|$ với $m, n$ là tham số. Có bao nhiêu cặp số nguyên $(m; n)$ để $\min f(x) = -5$.*

**Lời giải.** Từ đề bài suy ra đồ thị hàm số $y = |x^2 - 2mx - 1|$ luôn nằm phía trên đồ thị hàm số $y = |x - n - 2| + |x - n + 3| - 5$ và hai đồ thị có điểm chung với nhau (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-04-2.svg' | relative_url }}" alt="Đồ thị y = |x^2 - 2mx - 1| nằm phía trên y = |x-n-2| + |x-n+3| - 5">
  <figcaption>Minh họa Thí dụ 5</figcaption>
</figure>

Dẫn đến:
$$n - 3 \le m - \sqrt{m^2+1} < m + \sqrt{m^2+1} \le n + 2 \Leftrightarrow \begin{cases} n \le 3 + m - \sqrt{m^2+1} \\ n \ge -2 + m + \sqrt{m^2+1} \end{cases} \quad (*).$$
Suy ra $3 + m - \sqrt{m^2+1} \ge -2 + m + \sqrt{m^2+1} \Leftrightarrow m \in \{0; \pm 1; \pm 2\}$ (do $m \in \mathbb{Z}$).
- Với $m = 0$ từ $(*)$ suy ra $n \in \{-1; 0; 1; 2\}$.
- Với $m = 1$ từ $(*)$ suy ra $n \in \{1; 2\}$.
- Với $m = -1$ từ $(*)$ suy ra $n \in \{-1; 0\}$.
- Với $m = \pm 2$ từ $(*)$ suy ra $n \in \varnothing$.

*Kết luận:* Có $8$ bộ $(m; n)$ nguyên thỏa mãn bài toán.

---

**Thí dụ 6.** *Cho hàm số $f(x) = |\sqrt{-x^2 + 6x - 5} - mx + 1|$ với $m$ là tham số. Gọi $M_m = \max f(x)$ ứng với tham số $m$, tìm giá trị nhỏ nhất của $M_m$ đó.*

**Lời giải.** Nhận thấy $f(x)$ là hàm số liên tục, có tập xác định $D = [1; 5]$ nên luôn tồn tại giá trị lớn nhất với mọi $m$.
Do $M_m = \max f(x)$ suy ra $-M_m \le f(x) \le M_m \Leftrightarrow -M_m \le \sqrt{-x^2 + 6x - 5} - mx + 1 \le M_m$
$$\Leftrightarrow \begin{cases} \sqrt{-x^2 + 6x - 5} \le mx + M_m - 1 \\ \sqrt{-x^2 + 6x - 5} \ge mx - M_m - 1 \end{cases} \quad (*).$$

Đặt $y = \sqrt{-x^2 + 6x - 5}$, suy ra $y^2 = -x^2 + 6x - 5 \Leftrightarrow (x-3)^2 + y^2 = 4$ $(C)$.
$M_m = \max f(x)$ khi chỉ khi nửa đường tròn (phần đường tròn không dưới trục hoành) nằm trọn ở phần giữa hai đường thẳng $\Delta_1: y = mx - M_m - 1$ và $\Delta_2: y = mx + M_m - 1$; đồng thời có điểm chung với ít nhất một trong hai đường thẳng đó (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-04-3.svg' | relative_url }}" alt="Nửa đường tròn (x-3)^2 + y^2 = 4 nằm giữa hai đường thẳng song song Δ1 và Δ2">
  <figcaption>Minh họa Thí dụ 6: Nửa đường tròn tâm $I(3;0)$ bán kính $2$ và hai đường thẳng $\Delta_1, \Delta_2$</figcaption>
</figure>

Trong những giá trị $M_m$ thỏa mãn đó, giá trị nhỏ nhất của $M_m$ đạt được khi $\Delta_1, \Delta_2$ đều có điểm chung duy nhất với nửa đường tròn như hình vẽ trên.
Đường thẳng $\Delta_1$ đi qua điểm $A(5; 0)$, suy ra $0 = 5m - M_m - 1 \Leftrightarrow M_m = 5m - 1$.
Thay $M_m = 5m - 1$ vào phương trình của $\Delta_2$ ta được $\Delta_2: y = mx + 5m - 2$.
Do $\Delta_2$ tiếp xúc với nửa đường tròn nên:
$$d(I, \Delta_2) = R \Leftrightarrow \frac{|8m - 2|}{\sqrt{m^2 + 1}} = 2 \Leftrightarrow |4m - 1| = \sqrt{m^2 + 1} \Leftrightarrow \left[\begin{aligned} m &= 0 \\ m &= \frac{8}{15}. \end{aligned}\right.$$
- Với $m = 0 \Rightarrow M_m = -1$ vô lí, vì $f(x) = |\sqrt{-x^2 + 6x - 5} - mx + 1| \ge 0 \Rightarrow M_m \ge 0$.
- Với $m = \dfrac{8}{15} \Rightarrow M_m = \dfrac{5}{3}$ (thỏa mãn).

*Kết luận:* $\min M_m = \dfrac{5}{3}$ ứng với $m = \dfrac{8}{15}$.

---

**Thí dụ 7.** *Cho hàm số $f(x) = \left|\dfrac{mx - 2\sqrt{x+9}}{x+6}\right|$ với $m$ là tham số. Có tất cả bao nhiêu giá trị nguyên của $m$ để $0 < \min\limits_{[-1;1]} f(x) < 1$?*

**Lời giải.** Nhận thấy $f(x)$ liên tục trên đoạn $[-1; 1]$ nên luôn có giá trị nhỏ nhất trên $[-1; 1]$.
Xét hàm $h(x) = \dfrac{mx - 2\sqrt{x+9}}{x+6}$ trên đoạn $[-1; 1]$.
Do $h(0) = -1 < 0$ nên để $0 < \min\limits_{[-1;1]} f(x)$ thì $h(x) < 0, \; \forall x \in [-1; 1] \Leftrightarrow h(x) = 0$ vô nghiệm trên $[-1; 1]$. Suy ra $mx = 2\sqrt{x+9}$ vô nghiệm trên $[-1; 1]$ $(*)$.
Với $x = 0$, ta thấy không là nghiệm của phương trình $(*)$. Xét $x \in [-1; 1]\setminus\{0\}$. Từ $(*)$ suy ra:
Hàm số $m = t(x) = \dfrac{2\sqrt{x+9}}{x}$ có $t'(x) = \dfrac{-x-18}{x^2\sqrt{x+9}} < 0, \; \forall x \in [-1; 1]\setminus\{0\}$.

Ta có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-04-4.svg' | relative_url }}" alt="Bảng biến thiên của hàm số t(x) = 2 căn(x+9) / x trên [-1; 1]">
  <figcaption>Bảng biến thiên của $t(x)$ trên $[-1; 1]$</figcaption>
</figure>

Suy ra $-4\sqrt{2} < m < 2\sqrt{10}$. Do $m \in \mathbb{Z} \Rightarrow m \in A = \{-5; -4; -3; \dots; 6\}$.
Như vậy với $\begin{cases} h(0) = -1 \\ m \in A = \{-5; -4; -3; \dots; 6\} \end{cases} \Rightarrow 0 < \min\limits_{[-1;1]} f(x) \le 1$.
Bây giờ ta sẽ xét xem với những giá trị của $m \in A$ thì $\min\limits_{[-1;1]} f(x) < 1$ hay không. Ta có:
$$h'(x) = \frac{\left(m - \dfrac{1}{\sqrt{x+9}}\right)(x+6) - mx + 2\sqrt{x+9}}{(x+6)^2}.$$
Xét $h'(0) = 0 \Rightarrow m = -\dfrac{2}{3} \notin A$, nên với các giá trị của $m \in A = \{-5; -4; -3; \dots; 6\}$ thì $h(x)$ không đạt cực trị tại $x = 0$, kết hợp $h(x)$ liên tục trên đoạn $[-1; 1]$ suy ra $\min\limits_{[-1;1]} f(x) < 1$.

*Kết luận:* Có $12$ giá trị nguyên của tham số $m$ là $m \in \{-5; -4; -3; \dots; 6\}$.

---

**Thí dụ 8.** *Cho hàm số $f(x) = |x^3 - 2x^2 + 3| + mx$, với $m$ là tham số. Giá trị nhỏ nhất của hàm số $f(x)$ đạt giá trị lớn nhất là bao nhiêu?*

**Lời giải.** Dễ thấy hàm số $f(x)$ đã cho liên tục trên $\mathbb{R}$ và $\lim\limits_{x\to -\infty} f(x) = +\infty$, $\lim\limits_{x\to +\infty} f(x) = +\infty$. Suy ra hàm số $f(x)$ luôn tồn tại giá trị nhỏ nhất với mọi $m$.

Gọi $S = \min f(x) \Rightarrow \begin{cases} S \le f(-1) = -m \\ S \le f\left(\dfrac{3}{2}\right) = \dfrac{3m}{2} + \dfrac{15}{8}. \end{cases}$

Suy ra $\dfrac{3}{2}S + S \le \dfrac{3}{2}f(-1) + f\left(\dfrac{3}{2}\right) = -\dfrac{3}{2}m + \dfrac{3m}{2} + \dfrac{15}{8} = \dfrac{15}{8} \Rightarrow S \le \dfrac{3}{4}$.

Dấu đẳng thức xảy ra khi $-m = \dfrac{3}{2}m + \dfrac{15}{8} \Leftrightarrow m = -\dfrac{3}{4}$.
Thử lại với $m = -\dfrac{3}{4} \Rightarrow f(x) = |x^3 - 2x^2 + 3| - \dfrac{3}{4}x$, khảo sát hàm số này ta tìm được $\min f(x) = \dfrac{3}{4}$.

*Kết luận:* Giá trị nhỏ nhất của hàm số $f(x)$ có giá trị lớn nhất là $\dfrac{3}{4}$.

**Nhận xét.**
- *Đến đây chúng ta sẽ có suy nghĩ tại sao lại chọn $f(-1)$ và đặc biệt sao lại là $f\left(\dfrac{3}{2}\right)$?*
  Lý giải điều này như sau: $f(x) = |x^3 - 2x^2 + 3| + mx \ge S \Leftrightarrow |x^3 - 2x^2 + 3| \ge -mx + S$. Dẫn đến tương quan giữa đồ thị hàm số $y = |x^3 - 2x^2 + 3|$ $(C)$ và đường thẳng $d: y = -mx + S$. Dựa vào đồ thị ta có phán đoán đường thẳng $d$ đi qua điểm $A(-1; 0)$ (giao điểm duy nhất của đồ thị $(C)$ với trục hoành) và tiếp xúc với đồ thị $(C)$, từ đó tìm được hoành độ tiếp điểm $x = \dfrac{3}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/figures/fig-04-5.svg' | relative_url }}" alt="Đồ thị y = |x^3 - 2x^2 + 3| và tiếp tuyến qua (-1; 0) tiếp xúc tại x = 3/2">
  <figcaption>Minh họa Thí dụ 8: Đồ thị $(C): y = |x^3 - 2x^2 + 3|$ và tiếp tuyến $d$</figcaption>
</figure>

- *Ngoài cách dự đoán qua đồ thị, việc tìm được $x = \dfrac{3}{2}$ cũng có thể làm theo cách khác như sau:*
  Gọi $S = \min f(x)$, cần tìm $\max S$ do đó cần đánh giá theo chiều $S \le S_0$ nào đó. Dẫn đến chọn số $t > 0$ bất kỳ, ta có:
  $$\begin{cases} S \le f(-1) = -m \\ S \le f(t) = |t^3 - 2t^2 + 3| + mt \end{cases} \Rightarrow \begin{cases} tS \le -mt \\ S \le |t^3 - 2t^2 + 3| + mt. \end{cases}$$
  Suy ra $tS + S \le |t^3 - 2t^2 + 3| \Leftrightarrow (t+1)S \le |(t+1)(t^2 - 3t + 3)| \Leftrightarrow (t+1)S \le (t+1)(t^2 - 3t + 3) \Leftrightarrow S \le t^2 - 3t + 3, \; \forall t > 0$.
  Suy ra $S \le \min\limits_{(0; +\infty)} (t^2 - 3t + 3) = \dfrac{3}{4}$. Dấu đẳng thức xảy ra khi $t = \dfrac{3}{2}$.

---

**Thí dụ 9.** *Cho hàm số $f(x) = |8x^4 + mx^2 + n|$, với $m, n$ là các tham số. Biết $\max\limits_{[-1;1]} f(x) = 1$, tìm $m$ và $n$.*

**Lời giải.** Đặt $t = x^2$, với $x \in [-1; 1] \Rightarrow t \in [0; 1]$ và $f(t) = |8t^2 + mt + n|$.
Theo đề bài suy ra $\max\limits_{[0;1]} f(t) = 1$ nên:
$$\begin{cases} f(0) \le 1 \\ f(1) \le 1 \\ f\left(\dfrac{1}{2}\right) \le 1 \end{cases} \Leftrightarrow \begin{cases} |n| \le 1 \\ |8 + m + n| \le 1 \\ \left|2 + \dfrac{1}{2}m + n\right| \le 1 \end{cases} \Leftrightarrow \begin{cases} |n| \le 1 \\ |8 + m + n| \le 1 \\ |4 + m + 2n| \le 2. \end{cases}$$

Cộng theo vế các bất đẳng thức trên, suy ra $|n| + |8 + m + n| + |4 + m + 2n| \le 4$.
Mặt khác: $|n| + |8 + m + n| + |4 + m + 2n| \ge |n + 8 + m + n - 4 - m - 2n| = 4$.
Suy ra $|n| + |8 + m + n| + |4 + m + 2n| = 4$.
Đẳng thức xảy ra khi:
$$\begin{cases} |4 + m + 2n| = 2|n| = 2|8 + m + n| = 2 \\ n(8 + m + n) \ge 0 \\ (8 + m + 2n)(4 + m + 2n) \le 0 \end{cases} \Leftrightarrow \begin{cases} m = -8 \\ n = 1. \end{cases}$$
Thử lại khi $m = -8, n = 1$ thì $f(t) = |8t^2 - 8t + 1|$ thỏa mãn $\max\limits_{[0;1]} f(t) = 1$.

*Kết luận:* $m = -8, \; n = 1$.

---

### BÀI TẬP VẬN DỤNG

**Bài 1.** Cho hàm số $f(x) = |x^3 - 3x + m|$, với $m$ là tham số. Tìm tất cả các giá trị của $m$ để hàm số có giá trị lớn nhất trên đoạn $[0; 3]$ bằng $16$.

**Bài 2.** Cho $a$ là một hằng số thực, tìm tất cả các giá trị của tham số $m$ để $\max\limits_{[-1;1]} |x^2 + mx + a|$ đạt giá trị nhỏ nhất.

**Bài 3.** Cho hàm số $f(x) = |x^2 - 2mx - 1| - |x - m - 2| - |x - m + 3|$ với $m$ là tham số. Có bao nhiêu giá trị của $m$ để $\min f(x) = -5$.

**Bài 4.** Cho hàm số $f(x) = |8x^3 + 12x^2 - 3m - 2| + 2mx + m$ với $m$ là tham số. Tìm $m$ để $\min f(x) = -2$.

**Bài 5.** Cho hàm số $f(x) = |x^3 - 3x^2 + m|$, với $m$ là tham số. Hỏi $\max\limits_{[1;2]} f(x)$ có giá trị nhỏ nhất là bao nhiêu?

**Bài 6.** Cho hàm số $f(x) = |x^2 - 4x + m - 3| - 4x$, với $m$ là tham số. Tìm $m$ để $\min f(x) = -5$.

**Bài 7.** Cho hàm số $f(x) = |-x^2 + 3x + 2| + mx$, với $m$ là tham số. Tìm $m$ để $\min\limits_{[-1;2]} f(x) = -1$.

**Bài 8.** Cho hàm số $f(x) = \left|\dfrac{x^4 + ax + a}{x+1}\right|$, với $a$ là tham số. Gọi $M, m$ lần lượt là giá trị lớn nhất, nhỏ nhất của hàm số đã cho trên đoạn $[1; 2]$. Tìm tất cả các giá trị nguyên của $a$ để $M \ge 2m$.

**Bài 9.** Cho hàm số $f(x) = |2x^3 - 9x^2 + 12x + m|$, với $m$ là tham số. Có bao nhiêu số nguyên $m \in [-20; 20]$ để với mọi bộ ba số thực $a, b, c \in [1; 3]$ thì $f(a), f(b), f(c)$ là độ dài ba cạnh của một tam giác?

**Bài 10.** Gọi $M$ là giá trị lớn nhất của hàm số $f(x) = |x^2 + ax + b|$ trên đoạn $[-1; 3]$. Khi $M$ đạt giá trị nhỏ nhất, tìm $a$ và $b$.

**Bài 11.** Cho hai hàm số $f(x) = ax^2 + bx + c$ và $g(x) = cx^2 + bx + a$ với $a, b, c$ là tham số. Chứng minh rằng: Nếu $|f(x)| \le 1, \; \forall x \in [-1; 1]$ thì $|g(x)| \le 2, \; \forall x \in [-1; 1]$.
