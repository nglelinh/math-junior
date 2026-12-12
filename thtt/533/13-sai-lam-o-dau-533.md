---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp: Lời giải đã đúng chưa? (Số 529) & Xác suất nào?"
slug: "13-sai-lam-o-dau-533"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 533
month: 11
year: 2021
magazine_pages: "46–47"
pages: "46–47"
lang: vi
permalink: /thtt/533/13-sai-lam-o-dau-533/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải đã đúng chưa? *(Đề đăng trên TH&TT số 529, tháng 7 năm 2021)*

**Phân tích.** Xét BPT: $|x - m| > -x^2 + 2x + m\ (*)$.

Rõ ràng với $m = -1$ thì BPT $(*)$ trở thành:
$$|x + 1| > -x^2 + 2x - 1 \Leftrightarrow |x + 1| + (x - 1)^2 > 0.$$
BPT này luôn đúng với mọi $x \in \mathbb{R}$ (lưu ý là hệ $\begin{cases} x + 1 = 0 \\ x - 1 = 0 \end{cases}$ là vô nghiệm). Do đó có thể khẳng định lời giải của bạn *Dũng* là sai.

Bạn *Dũng* đã sai ở chỗ, từ nhận xét: $|x - m| + (x - 1)^2 \ge 0,\ \forall x \in \mathbb{R}$ suy ra BPT $|x - m| + (x - 1)^2 > m + 1,\ \forall x \in \mathbb{R} \Leftrightarrow m + 1 < 0$. Đúng là $|x - m| + (x - 1)^2 > m + 1,\ \forall x \in \mathbb{R}$, tuy nhiên đây là biểu thức phụ thuộc vào $m$ và GTNN của nó trên $\mathbb{R}$ là hàm số theo $m$ nên để làm theo cách trên cần xác định $f(m) = \min\limits_{x \in \mathbb{R}}\bigl(|x - m| + (x - 1)^2\bigr)$ và giải BPT: $f(m) > m + 1$.

**Lời giải đúng** *(của bạn La Đại Cương, GV THPT Cam Lộ, Quảng Trị)*.

**Cách 1.** Xét BPT: $|x - m| > -x^2 + 2x + m\ (*)$.

- **TH1:** Với $x \ge m$ thì $(*)$ trở thành:
  $$x - m > -x^2 + 2x + m \Leftrightarrow x^2 - x - 2m > 0 \Leftrightarrow \left(x - \frac{1}{2}\right)^2 - \frac{1 + 8m}{4} > 0 \quad (1).$$
  Để thỏa yêu cầu bài toán thì điều kiện cần là $(1)$ đúng với mọi $x \ge m$.
  - **TH1a:** Nếu $m \ge \dfrac{1}{2}$ thì
    $$\min_{x \ge m}\left(\left(x - \frac{1}{2}\right)^2 - \frac{1 + 8m}{4}\right) = \left(m - \frac{1}{2}\right)^2 - \frac{1 + 8m}{4} = m^2 - 3m.$$
    Do đó để thỏa mãn $(1)$ thì ta phải có: $m^2 - 3m > 0 \overset{\text{ĐK: } m \ge \frac{1}{2}}{\Longleftrightarrow} m > 3$.
  - **TH1b:** Nếu $m < \dfrac{1}{2}$ thì
    $$\min_{x \ge m}\left(\left(x - \frac{1}{2}\right)^2 - \frac{1 + 8m}{4}\right) = \left(\frac{1}{2} - \frac{1}{2}\right)^2 - \frac{1 + 8m}{4} = -\frac{1 + 8m}{4}.$$
    Do đó để thỏa mãn $(1)$ thì ta phải có: $-\dfrac{1 + 8m}{4} > 0 \overset{\text{ĐK: } m < \frac{1}{2}}{\Longleftrightarrow} m < -\dfrac{1}{8}$.

  Tóm lại, những giá trị $m$ thỏa mãn TH1 là: $m \in \left(-\infty; -\dfrac{1}{8}\right) \cup (3; +\infty)$.

- **TH2:** Với $x < m$ thì $(*)$ trở thành:
  $$m - x > -x^2 + 2x + m \Leftrightarrow x^2 - 3x > 0 \Leftrightarrow \left[\begin{array}{l} x > 3 \\ x < 0 \end{array}\right. \quad (2).$$
  Để thỏa mãn yêu cầu bài toán thì điều kiện cần là $(2)$ đúng với mọi $x < m$. Do đó ta phải có $m \le 0$.

Từ những kết quả trên thì ta suy ra được các giá trị cần tìm của $m$ là: $m < -\dfrac{1}{8}$.

**Cách 2.** Xét BPT: $|x - m| > -x^2 + 2x + m\ (*)$.

- **TH1:** Nếu $-x^2 + 2x + m < 0 \Leftrightarrow m < x^2 - 2x$ với $\forall x \in \mathbb{R}$ thì thỏa mãn được bài toán. Mặt khác ta có $\min\limits_{\mathbb{R}}(x^2 - 2x) = -1$. Do đó $m < -1$ thỏa mãn yêu cầu của bài toán.
- **TH2:** Nếu $-x^2 + 2x + m \ge 0$ thì:
  $$(*) \Leftrightarrow \begin{cases} m \ge x^2 - 2x \\ \left[\begin{array}{l} x - m > -x^2 + 2x + m \\ x - m < x^2 - 2x - m \end{array}\right. \end{cases} \Leftrightarrow \begin{cases} m \ge x^2 - 2x \\ \left[\begin{array}{l} m < \dfrac{x^2 - x}{2} \\ 0 < x^2 - 3x \end{array}\right. \end{cases} \Leftrightarrow \left[\begin{array}{l} \begin{cases} m \ge x^2 - 2x \\ 0 < x^2 - 3x \end{cases} \quad (1) \\[10pt] \begin{cases} m \ge x^2 - 2x \\ m < \dfrac{x^2 - x}{2} \end{cases} \quad (2) \end{array}\right.$$

Trên cùng hệ trục $Oxy$ ta thực hiện:
- Vẽ đường thẳng $y = m$ song song hoặc trùng $Ox$ (tùy thuộc vào giá trị của $m$).
- Vẽ parabol $(P): y = x^2 - 2x$ với đỉnh $I(1; -1)$ và đi qua $2$ điểm $O(0; 0),\ M(3; 3)$. Đồng thời chú ý đến $2$ nhánh tương ứng với $x \in (-\infty; 0) \cup (3; +\infty)$.
- Vẽ parabol $(P'): y = \dfrac{x^2 - x}{2}$ với đỉnh $J\left(\dfrac{1}{2}; -\dfrac{1}{8}\right)$ và đi qua $2$ điểm $O(0; 0),\ M(3; 3)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/figures/fig-13-1.svg' | relative_url }}" alt="Đồ thị hai parabol y = x^2 - 2x, y = (x^2 - x)/2 và đường thẳng y = m">
</figure>

Qua các đồ thị thì ta suy ra được:
- Để $(1)$ có nghiệm thì $m > 0$ (tuy nhiên nghiệm $x \in (-\infty; 0) \cup (3; +\infty)$).
- Với $m \in \left[-1; -\dfrac{1}{8}\right)$ thì $(2)$ được thỏa mãn với $\forall x \in \mathbb{R}$.

Do đó trong TH2 thì $(*)$ thỏa mãn khi $m \in \left[-1; -\dfrac{1}{8}\right)$. Tóm lại, các giá trị $m$ thỏa yêu cầu bài toán là $m < -\dfrac{1}{8}$.

**Nhận xét.** Đây là bài toán bất phương trình có chứa tham số hay. Ngoài hai cách giải trên của bạn *La Đại Cương*, bạn *Nguyễn Hùng Cường*, xã Nhơn Mỹ, TX. An Nhơn, Bình Định cũng phát hiện đúng sai lầm và đóng góp một cách giải tương tự như cách 1 trên. Xin hoan nghênh hai bạn.

*KIHIVI*

## Xác suất nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/photos/illus-sai-lam-boy.webp' | relative_url }}" alt="Minh họa chuyên mục Sai lầm ở đâu?">
</figure>

**Đề bài.** *Một đoàn tàu gồm $12$ toa tàu, mỗi toa đều có thể chở được nhiều hơn $7$ người. Ban đầu cả $12$ toa đều không có người. Có $7$ hành khách lên tàu và vào ngẫu nhiên các toa. Tính xác suất để có đúng $3$ toa tàu có người (làm tròn đến chữ số thập phân thứ ba).*

**A.** $0,123$. &emsp; **B.** $0,011$. &emsp; **C.** $0,017$. &emsp; **D.** $0,087$.

**Bạn Thảo Linh đề xuất lời giải:**

Vì $7$ hành khách lên ngẫu nhiên $12$ toa tàu nên số phần tử của không gian mẫu là $n(\Omega) = 12^7$.

Ta sẽ tính xác suất để có đúng $1$ toa không có người. Đánh số các toa từ $1$ đến $12$. Gọi $A_i$ là biến cố toa thứ $i$ không có người, $i = 1, 2, \dots, 12$. Số cách $7$ hành khách lên tàu sao cho toa thứ $i$ không có người là $11^7$, với $i = 1, 2, \dots, 12$. Xác suất để toa thứ $i$ không có người là $P(A_i) = \left(\dfrac{11}{12}\right)^7$, với $i = 1, 2, \dots, 12$.

Có $C_{12}^3$ cách chọn ra $3$ toa từ $12$ toa. Chẳng hạn $3$ toa được chọn là các toa $a, b, c$. Xác suất để các toa $a, b, c$ có người và các toa $i \in \{1, 2, \dots, 12\} \setminus \{a, b, c\}$ không có người là:
$$P(\overline{A_a}) \cdot P(\overline{A_b}) \cdot P(\overline{A_c}) \cdot \prod_{i \in \{1, 2, \dots, 12\} \setminus \{a, b, c\}} P(A_i) = \left(\left(\frac{11}{12}\right)^7\right)^9 \cdot \left(1 - \left(\frac{11}{12}\right)^7\right)^3.$$

Do vậy, xác suất để có đúng $3$ toa có người là $C_{12}^3 \cdot \left(\left(\dfrac{11}{12}\right)^7\right)^9 \cdot \left(1 - \left(\dfrac{11}{12}\right)^7\right)^3 \approx 0,087$. Chọn đáp án **D**.

**Bạn có đồng ý với kết quả trên không?**

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
