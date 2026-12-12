---
layout: thtt_article
title: "Giải bất phương trình vô tỉ bằng những phương pháp thông dụng"
slug: 05-giai-bat-phuong-trinh-vo-ti-bang-nhung-phuong-phap-thong-dung
section: "Chuẩn bị cho kỳ thi THPT Quốc gia"
author: "Phạm Trọng Thư (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 471
month: "09"
year: 2016
magazine_pages: "10–14"
pages: [12, 13, 14, 15, 16]
lang: vi
permalink: /thtt/471/05-giai-bat-phuong-trinh-vo-ti-bang-nhung-phuong-phap-thong-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/471/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi THPT Quốc gia">
</figure>

*Những năm gần đây, hầu như trong đề thi toán THPT quốc gia hay đề thi chọn HSG Toán cấp THPT thường có bài toán giải bất phương trình (BPT) vô tỉ. Có lẽ đây là loại toán mà nhiều học sinh lúng túng nhất, HS rất ngại va chạm mỗi khi giáo viên cho bài tập về loại này bởi lẽ chúng có rất nhiều cách giải khác và các phương pháp khác. Một số phương pháp thông dụng để giải quyết chúng là:*

- *Phương pháp sử dụng các phép biến đổi tương đương và các tính chất về căn.*
- *Phương pháp đặt ẩn phụ.*
- *Phương pháp phân khoảng tập xác định.*
- *Phương pháp nhân liên hợp.*
- *Phương pháp đánh giá.*
- *Phương pháp sử dụng tính đơn điệu của hàm số.*
- *Phương pháp vectơ,…*

*Do phạm vi bài báo, chúng tôi chỉ đề cập một số phương pháp giải cho là cần thiết đối với học sinh THPT thông qua một loạt thí dụ minh họa và bài tập tự luyện với hi vọng sẽ giúp ích cho HS một phần nào trong việc rèn luyện kĩ năng giải toán cũng như phát triển tư duy để làm dạng toán này.*

---

## 1. Giải BPT vô tỉ bằng phương pháp sử dụng các phép biến đổi tương đương

### Thí dụ 1
Giải bất phương trình

$$(x^2 - 4x)\sqrt{2x^2 - 5x - 3} \ge 0 \qquad (1).$$

**Lời giải.** Xét hai trường hợp:

- **TH1:** $2x^2 - 5x - 3 = 0 \Leftrightarrow \left[\begin{array}{l} x = -\dfrac{1}{2} \\ x = 3. \end{array}\right.$
- **TH2:** $\begin{cases} 2x^2 - 5x - 3 > 0 \\ x^2 - 4x \ge 0 \end{cases} \Leftrightarrow \begin{cases} \left[\begin{array}{l} x < -\dfrac{1}{2} \\ x > 3 \end{array}\right. \\ \left[\begin{array}{l} x \le 0 \\ x \ge 4 \end{array}\right. \end{cases} \Leftrightarrow \left[\begin{array}{l} x < -\dfrac{1}{2} \\ x \ge 4. \end{array}\right.$

Từ hai trường hợp trên ta suy ra được tập nghiệm của BPT $(1)$ là

$$S = \left(-\infty; -\frac{1}{2}\right] \cup \{3\} \cup [4; +\infty). \quad \square$$

*Nhận xét.* Bài toán trên là một dạng BPT đơn giản nhưng rất nhiều HS không tìm ra được đầy đủ các nghiệm của nó. Lỗi HS thường mắc phải khi giải bài toán này là sử dụng biến đổi $A\sqrt{B} \ge 0 \Leftrightarrow \begin{cases} B \ge 0 \\ A \ge 0 \end{cases} (!)$. Khi đó sẽ tìm được tập nghiệm $\left(-\infty; -\dfrac{1}{2}\right] \cup [4; +\infty)$. Đây là biến đổi sai, làm mất nghiệm $x = 3$. Biến đổi đúng là

$$A\sqrt{B} \ge 0 \Leftrightarrow \left[\begin{array}{l} B = 0 \\ \begin{cases} B > 0 \\ A \ge 0. \end{cases} \end{array}\right.$$

---

## 2. Giải BPT vô tỉ bằng phương pháp đặt ẩn phụ

### Thí dụ 2
Giải bất phương trình

$$\sqrt{x} + 2\sqrt{2x + 1} \le 2x \qquad (2).$$

**Lời giải.** ĐK: $x \ge 0$. Đặt $t = \sqrt{x} \Rightarrow x = t^2$, $t \ge 0$. Thay vào BPT $(2)$ ta được:

$$t + 2\sqrt{2t^2 + 1} \le 2t^2 \Leftrightarrow 2\sqrt{2t^2 + 1} \le 2t^2 - t$$

$$\Leftrightarrow \begin{cases} 2t^2 - t \ge 0 \\ 4(2t^2 + 1) \le 4t^4 - 4t^3 + t^2 \end{cases} \Leftrightarrow \begin{cases} \left[\begin{array}{l} t \le 0 \\ t \ge \dfrac{1}{2} \end{array}\right. \\ 4t^4 - 4t^3 - 7t^2 - 4 \ge 0 \quad (*). \end{cases}$$

- Với $t \le 0$, kết hợp ĐK $t \ge 0$ ta được $t = 0$. Khi đó $(*)$ vô nghiệm.
- Với $t \ge \dfrac{1}{2}$, $(*) \Leftrightarrow (t - 2)(4t^3 + 4t^2 + t + 2) \ge 0 \Leftrightarrow t \ge 2 \Rightarrow \sqrt{x} \ge 2 \Leftrightarrow x \ge 4$.

Kết hợp ĐK $x \ge 0$, ta được tập nghiệm của BPT $(2)$ là $S = [4; +\infty)$. $\square$

### Thí dụ 3
Giải bất phương trình

$$\sqrt{4x^2 - 7x + 9} - \sqrt{x} \ge 4x - 6 \qquad (3).$$

**Lời giải.** ĐK: $x \ge 0$. Khi đó BPT $(3)$ tương đương với

$$\sqrt{(2x - 3)^2 + 5x} - \sqrt{x} \ge 2(2x - 3) \quad (*).$$

- Dễ thấy $x = 0$ là một nghiệm của BPT $(3)$.
- Với $x > 0$, chia hai vế của BPT $(*)$ cho $\sqrt{x}$ ta được

$$\sqrt{\frac{(2x - 3)^2}{x} + 5} - 1 \ge \frac{2(2x - 3)}{\sqrt{x}} \quad (**).$$

Đặt $t = \dfrac{2x - 3}{\sqrt{x}}$. Khi đó $(**)$ trở thành

$$\sqrt{t^2 + 5} \ge 2t + 1 \Leftrightarrow \left[\begin{array}{l} t \le -\dfrac{1}{2} \\ \begin{cases} t > -\dfrac{1}{2} \\ t^2 + 5 \ge (2t + 1)^2 \end{cases} \end{array}\right. \Leftrightarrow t \le \frac{2}{3}$$

$$\Rightarrow \frac{2x - 3}{\sqrt{x}} \le \frac{2}{3} \Leftrightarrow \begin{cases} x > 0 \\ 6(\sqrt{x})^2 - 2\sqrt{x} - 9 \le 0 \end{cases} \Leftrightarrow 0 < \sqrt{x} \le \frac{1 + \sqrt{55}}{6} \Leftrightarrow 0 < x \le \frac{28 + \sqrt{55}}{18}.$$

Từ các trường hợp trên, ta tìm được tập nghiệm của BPT $(3)$ là $S = \left[0; \dfrac{28 + \sqrt{55}}{18}\right]$. $\square$

### Thí dụ 4
Giải bất phương trình

$$3(x - 2)\sqrt{x^3 - 1} > x^3 + x^2 - 17x + 18 \qquad (4).$$

**Lời giải.** ĐK: $x \ge 1$ $(*)$. Đặt $\begin{cases} a = \sqrt{x - 1}, \; a \ge 0 \\ b = \sqrt{x^2 + x + 1}, \; b > 0. \end{cases}$ Khi đó BPT $(4)$ trở thành

$$(3a^2 - 3)ab > (a^2 + 1)b^2 - 18a^2$$

$$\Leftrightarrow (3a^3 b - a^2 b^2) - (3ab - b^2) + (18a^2 - 2b^2) > 0$$

$$\Leftrightarrow a^2 b(3a - b) - b(3a - b) + 2(3a - b)(3a + b) > 0$$

$$\Leftrightarrow (3a - b)(a^2 b + b + 6a) > 0 \quad (**).$$

Vì $a \ge 0, b > 0$ nên từ $(**)$ suy ra $3a - b > 0$

$$\Rightarrow 3\sqrt{x - 1} > \sqrt{x^2 + x + 1} \Leftrightarrow 9(x - 1) > x^2 + x + 1 \Leftrightarrow 4 - \sqrt{6} < x < 4 + \sqrt{6}.$$

Kết hợp với ĐK $(*)$, ta được tập nghiệm của BPT $(4)$ là $S = (4 - \sqrt{6}; 4 + \sqrt{6})$. $\square$

*Nhận xét.* Qua thí dụ 2, 3, 4 trên ta thấy việc chọn biểu thức nào thích hợp trong bài toán làm ẩn phụ là điều cần thiết, bởi vì đa số bài toán BPT vô tỉ thoạt nhìn ta không thể thấy ngay cách đặt ẩn phụ mà phải qua một số phép biến đổi cơ bản mới tìm được chúng nhằm chuyển BPT ban đầu phức tạp thành BPT mới đơn giản hơn hoặc dễ giải hơn.

---

## 3. Giải BPT vô tỉ bằng phương pháp phân khoảng tập xác định

### Thí dụ 5
Giải bất phương trình

$$\sqrt{x^2 + 3x + 2} + \sqrt{x^2 + 2x} \ge \sqrt{x^2 + 7x + 10} \qquad (5).$$

**Lời giải.** ĐK: $\begin{cases} x^2 + 3x + 2 \ge 0 \\ x^2 + 2x \ge 0 \\ x^2 + 7x + 10 \ge 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x \ge 0 \\ x = -2 \\ x \le -5. \end{array}\right.$

- Rõ ràng $x = -2$ thỏa mãn BPT $(5)$.
- Xét $x \ge 0$, khi đó BPT $(5)$ được viết lại

$$\sqrt{(x + 2)(x + 1)} + \sqrt{x(x + 2)} \ge \sqrt{(x + 5)(x + 2)}$$

$$\Leftrightarrow \sqrt{x + 1} + \sqrt{x} \ge \sqrt{x + 5} \Leftrightarrow 2\sqrt{x^2 + x} \ge 4 - x$$

$$\Leftrightarrow \left[\begin{array}{l} \begin{cases} x^2 + x \ge 0 \\ 4 - x \le 0 \end{cases} \\ \begin{cases} 4 - x \ge 0 \\ 4(x^2 + x) \ge (4 - x)^2 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \begin{cases} \left[\begin{array}{l} x \le -1 \\ x \ge 0 \end{array}\right. \\ x \ge 4 \end{cases} \\ \begin{cases} x \le 4 \\ 3x^2 + 12x - 16 \ge 0 \end{cases} \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x \ge 4 \\ x \le \dfrac{-6 - 2\sqrt{21}}{3} \\ \dfrac{-6 + 2\sqrt{21}}{3} \le x \le 4. \end{array}\right.$$

Kết hợp với ĐK $x \ge 0$, suy ra BPT $(5)$ có nghiệm $x \ge \dfrac{-6 + 2\sqrt{21}}{3}$.

- Xét $x \le -5$, khi đó BPT $(5)$ được viết lại

$$\sqrt{-x - 1} + \sqrt{-x} \ge \sqrt{-x - 5} \Leftrightarrow 2\sqrt{x^2 + x} \ge x - 4.$$

Ta thấy BPT này luôn thỏa mãn với mọi $x \le -5$.

Từ các trường hợp trên, ta tìm được tập nghiệm của BPT $(5)$ là

$$S = (-\infty; -5] \cup \{-2\} \cup \left[\frac{-6 + 2\sqrt{21}}{3}; +\infty\right). \quad \square$$

*Nhận xét.* Dễ thấy bài toán trên không thể sử dụng phép khai phương được, BPT có xuất hiện nhân tử chung $\sqrt{|x + 2|}$ nên ta sử dụng phương pháp phân khoảng tập xác định là phương pháp chia tập điều kiện của BPT đã cho thành các miền nhỏ và xét những BPT thu được trong từng khoảng ta có thể nhận được các BPT đơn giản hơn hoặc dễ giải hơn.

---

## 4. Giải BPT vô tỉ bằng phương pháp nhân liên hợp

### Thí dụ 6
Giải bất phương trình

$$\sqrt{10x + 11} + \sqrt{3x - 2} \ge \sqrt{9x + 13} + \sqrt{2x} \qquad (6).$$

**Lời giải.** ĐK: $x \ge \dfrac{2}{3}$. Khi đó BPT $(6)$ tương đương với

$$(\sqrt{10x + 11} - \sqrt{9x + 13}) + (\sqrt{3x - 2} - \sqrt{2x}) \ge 0$$

$$\Leftrightarrow \frac{x - 2}{\sqrt{10x + 11} + \sqrt{9x + 13}} + \frac{x - 2}{\sqrt{3x - 2} + \sqrt{2x}} \ge 0 \Leftrightarrow (x - 2)f(x) \ge 0 \quad (*),$$

với $f(x) = \dfrac{1}{\sqrt{10x + 11} + \sqrt{9x + 13}} + \dfrac{1}{\sqrt{3x - 2} + \sqrt{2x}}$.

Mà $f(x) > 0, \; \forall x \ge \dfrac{2}{3}$, nên $(*) \Leftrightarrow x \ge 2$. Kết hợp với ĐK $x \ge \dfrac{2}{3}$, ta được tập nghiệm của BPT $(6)$ là $S = [2; +\infty)$. $\square$

### Thí dụ 7
Giải bất phương trình

$$\sqrt{3x - 2} + 3x^2 + 9 > 20x + \sqrt{7 - x} \qquad (7).$$

**Lời giải.** ĐK: $\dfrac{2}{3} \le x \le 7$ $(*)$. Khi đó BPT $(7)$ tương đương với

$$(\sqrt{3x - 2} - 4) + (1 - \sqrt{7 - x}) + 3x^2 - 20x + 12 > 0$$

$$\Leftrightarrow \frac{3x - 18}{\sqrt{3x - 2} + 4} + \frac{x - 6}{1 + \sqrt{7 - x}} + (x - 6)(3x - 2) > 0$$

$$\Leftrightarrow (x - 6)\left(\frac{3}{\sqrt{3x - 2} + 4} + \frac{1}{1 + \sqrt{7 - x}} + 3x - 2\right) > 0 \Leftrightarrow (x - 6)g(x) > 0 \quad (**),$$

với $g(x) = \dfrac{3}{\sqrt{3x - 2} + 4} + \dfrac{1}{1 + \sqrt{7 - x}} + 3x - 2$.

Mà $g(x) > 0, \; \forall x \in \left[\dfrac{2}{3}; 7\right]$, nên $(**) \Leftrightarrow x > 6$. Kết hợp với ĐK $(*)$, ta được tập nghiệm của BPT $(7)$ là $S = (6; 7]$. $\square$

### Thí dụ 8
Giải bất phương trình

$$4\sqrt{5 - x} + \sqrt{13 + 3x} \le x^2 - 6x + 17 \qquad (8).$$

**Lời giải.** ĐK: $-\dfrac{13}{3} \le x \le 5$ $(*)$. Khi đó BPT $(8)$ tương đương với

$$4\left(\sqrt{5 - x} - \left(\frac{7}{3} - \frac{x}{3}\right)\right) + \left(\sqrt{13 + 3x} - \left(\frac{x}{3} + \frac{11}{3}\right)\right) - (x^2 - 5x + 4) \le 0$$

$$\Leftrightarrow 4 \cdot \frac{5 - x - \left(\dfrac{7}{3} - \dfrac{x}{3}\right)^2}{\sqrt{5 - x} + \left(\dfrac{7}{3} - \dfrac{x}{3}\right)} + \frac{13 + 3x - \left(\dfrac{x}{3} + \dfrac{11}{3}\right)^2}{\sqrt{13 + 3x} + \left(\dfrac{x}{3} + \dfrac{11}{3}\right)} - (x^2 - 5x + 4) \le 0$$

$$\Leftrightarrow -(x^2 - 5x + 4)k(x) \le 0 \quad (**),$$

với $k(x) = 1 + \dfrac{4}{3\sqrt{5 - x} + 7 - x} + \dfrac{1}{3\sqrt{13 + 3x} + x + 11}$.

Mà $k(x) > 0, \; \forall x \in \left[-\dfrac{13}{3}; 5\right]$, nên $(**) \Leftrightarrow -(x^2 - 5x + 4) \le 0 \Leftrightarrow \left[\begin{array}{l} x \le 1 \\ x \ge 4. \end{array}\right.$

Kết hợp với ĐK $(*)$ ta được tập nghiệm của BPT $(8)$ là $S = \left[-\dfrac{13}{3}; 1\right] \cup [4; 5]$. $\square$

*Nhận xét.* Trong một số dạng BPT vô tỉ nếu biết sử dụng biểu thức liên hợp một cách khéo léo thì ta sẽ có lời giải rất ngắn gọn và ấn tượng. Vậy khi nào ta dùng chúng, dấu hiệu gì giúp ta suy đoán bài toán đã cho có sử dụng phương pháp đó. Qua thí dụ 6, 7, 8 ta đều biến đổi BPT về một trong các dạng $h(x) > 0$ (hay $\ge, <, \le$).

- Ở thí dụ 6 ta đã vận dụng trực tiếp phương pháp.
- Ở thí dụ 7 ta cần phát hiện vế trái của $h(x) > 0$, với $h(x) = \sqrt{3x - 2} + 3x^2 + 9 - 20x - \sqrt{7 - x}$ có một nghiệm đơn $x_0 = 6$ (HS chỉ cần bấm máy tính bỏ túi là xong) để từ đó ta đưa được BPT ban đầu về dạng $(x - 6)g(x) > 0$. Với $\sqrt{3x - 2}$, giả sử lượng liên hợp là $a$, cần tìm $a$ sao cho $\sqrt{3x_0 - 2} - a = 0 \Rightarrow a = 4$. Tương tự với $\sqrt{7 - x}$ ta được $1 - \sqrt{7 - x}$, dẫn tới BPT $(a)$: $(\sqrt{3x - 2} - 4) + (1 - \sqrt{7 - x}) + 3x^2 - 20x + 12 > 0$.
- Ở thí dụ 8 ta cần phát hiện vế trái của $h(x) \le 0$, với $h(x) = 4\sqrt{5 - x} + \sqrt{13 + 3x} - (x^2 - 6x + 17)$ có hai nghiệm $x_1 = 1; x_2 = 4$. Với $\sqrt{5 - x}$, giả sử lượng liên hợp là $r_1(x) = a_1 x + b_1$. Cần tìm $a_1, b_1$ sao cho

$$\begin{cases} \sqrt{5 - x_1} - (a_1 x_1 + b_1) = 0 \\ \sqrt{5 - x_2} - (a_1 x_2 + b_1) = 0 \end{cases} \Leftrightarrow \begin{cases} a_1 = -\dfrac{1}{3} \\ b_1 = \dfrac{7}{3}. \end{cases}$$

Từ đó xuất hiện $\sqrt{5 - x} - \left(\dfrac{7}{3} - \dfrac{x}{3}\right)$ và tương tự $\sqrt{13 + 3x} - \left(\dfrac{x}{3} + \dfrac{11}{3}\right)$, dẫn tới BPT $(b)$.

---

## 5. Giải BPT vô tỉ bằng phương pháp đánh giá

### Thí dụ 9
Giải bất phương trình

$$\sqrt[4]{(x - 3)(5 - x)} + \sqrt[4]{x - 3} + \sqrt[4]{5 - x} + 6(x - 1)\sqrt{3(x - 1)} \le x^3 - 3x^2 + 3x + 29 \qquad (9).$$

**Lời giải.** ĐK: $3 \le x \le 5$. Áp dụng BĐT Cauchy, ta có

$$\begin{cases} \sqrt[4]{(x - 3)(5 - x)} \le \sqrt{\dfrac{x - 3 + 5 - x}{2}} = 1 \\ 6(x - 1)\sqrt{3(x - 1)} = 2\sqrt{27(x - 1)^3} \le (x - 1)^3 + 27. \end{cases}$$

Áp dụng BĐT Bunyakovsky, ta có

$$\sqrt[4]{x - 3} + \sqrt[4]{5 - x} \le \sqrt{2(\sqrt{x - 3} + \sqrt{5 - x})} \le \sqrt{2\sqrt{2(x - 3 + 5 - x)}} = 2.$$

Cộng ba BĐT trên lại vế theo vế, ta được $(9)$. Đẳng thức trong $(9)$ xảy ra khi $x = 4$. Từ đó, có tập nghiệm của BPT $(9)$ là $S = [3; 5]$. $\square$

*Nhận xét.* Thông thường giải BPT $f(x) \le g(x)$ hoặc $f(x) \ge g(x)$ trong đó $f(x)$ và $g(x)$ xác định trên $D$ bằng phương pháp đánh giá ta thường sử dụng các BĐT cổ điển quen thuộc như BĐT Cauchy, BĐT Bunyakovsky,… và nắm được tính chất sau:

Nếu $\left[\begin{array}{l} \begin{cases} f(x) \le h(x) \\ g(x) \ge h(x) \end{cases}, \; \forall x \in D \\ \begin{cases} f(x) \ge h(x) \\ g(x) \le h(x) \end{cases}, \; \forall x \in D \end{array}\right.$ thì $f(x) = g(x)$ với $x \in D \Leftrightarrow \begin{cases} f(x) = h(x) \\ g(x) = h(x). \end{cases}$

---

## 6. Giải BPT vô tỉ bằng phương pháp sử dụng tính đơn điệu của hàm số

### Thí dụ 10
Giải bất phương trình

$$3x\left(2 + \sqrt{36x^2 + 3}\right) + (4x + 1)\left(1 + \sqrt{4x^2 + 2x + 1}\right) < 0.$$

**Lời giải.** BPT đã cho được viết lại dạng

$$(4x + 1)\left(2 + \sqrt{(4x + 1)^2 + 3}\right) < (-6x)\left(2 + \sqrt{(-6x)^2 + 3}\right) \quad (*).$$

Xét hàm số $f(t) = t\left(2 + \sqrt{t^2 + 3}\right)$ xác định và liên tục trên $\mathbb{R}$, có

$$f'(t) = 2 + \sqrt{t^2 + 3} + \frac{t^2}{\sqrt{t^2 + 3}} > 0, \quad \forall t \in \mathbb{R}$$

nên hàm số đồng biến trên $\mathbb{R}$. Từ $(*)$ có $f(4x + 1) < f(-6x)$, suy ra $4x + 1 < -6x \Leftrightarrow x < -\dfrac{1}{10}$.

Vậy tập nghiệm của BPT đã cho là $S = \left(-\infty; -\dfrac{1}{10}\right)$. $\square$

*Nhận xét.* Khi giải các bài toán BPT vô tỉ bằng phương pháp sử dụng tính đơn điệu của hàm số ngoài việc nhìn ra hàm đại diện, HS cần lưu ý thêm:

- Nếu hàm số $y = f(x)$ đồng biến và liên tục trên khoảng $K$ thì $f(u) > f(v) \Leftrightarrow u > v$ trên $K$.
- Nếu hàm số $y = f(x)$ nghịch biến và liên tục trên khoảng $K$ thì $f(u) > f(v) \Leftrightarrow u < v$ trên $K$.

---

## 7. Giải BPT vô tỉ bằng phương pháp vectơ

### Thí dụ 11
Giải bất phương trình

$$(3 - 2x)\sqrt{2x - 1} + \sqrt{5 - 4x} \ge 2\sqrt{10 - 17x + 10x^2 - 2x^3}.$$

**Lời giải.** ĐK: $\dfrac{1}{2} \le x \le \dfrac{5}{4}$ $(*)$. Xét hai vectơ $\vec{u} = (3 - 2x; 1)$; $\vec{v} = (\sqrt{2x - 1}; \sqrt{5 - 4x})$. Ta có:

$$\vec{u}\cdot \vec{v} = (3 - 2x)\sqrt{2x - 1} + \sqrt{5 - 4x}, \qquad |\vec{u}|\cdot |\vec{v}| = 2\sqrt{10 - 17x + 10x^2 - 2x^3}.$$

Suy ra BPT đã cho có dạng $\vec{u}\cdot \vec{v} \ge |\vec{u}|\cdot |\vec{v}|$

$$\Rightarrow \vec{u}, \vec{v} \text{ cùng hướng} \Leftrightarrow \frac{3 - 2x}{\sqrt{2x - 1}} = \frac{1}{\sqrt{5 - 4x}} > 0$$

$$\Rightarrow (3 - 2x)^2(5 - 4x) = 2x - 1 \Leftrightarrow (x - 1)(16x^2 - 52x + 46) = 0 \Leftrightarrow x = 1.$$

Đối chiếu với ĐK $(*)$ ta thấy $x = 1$ là nghiệm của BPT đã cho. $\square$

*Nhận xét.* Để giải các bài toán BPT vô tỉ bằng phương pháp vectơ, ta thường sử dụng các đánh giá sau:

- $|\vec{u}| + |\vec{v}| \ge |\vec{u} + \vec{v}|$, đẳng thức xảy ra khi hai vectơ $\vec{u}, \vec{v}$ cùng hướng.
- $\big||\vec{u}| - |\vec{v}|\big| \le |\vec{u} - \vec{v}|$, đẳng thức xảy ra khi hai vectơ $\vec{u}, \vec{v}$ cùng hướng.
- $\vec{u}\cdot \vec{v} \le |\vec{u}|\cdot |\vec{v}|$, đẳng thức xảy ra khi hai vectơ $\vec{u}, \vec{v}$ cùng hướng.

---

## Bài tập tự luyện

Giải các bất phương trình sau:

1. $2x^2 + 5x + \sqrt{x^2 + 2x + 4} + 2(x + 1)\sqrt{x^2 + 2x + 4} \le 6$.
2. $\sqrt{4x^2 + 30x - 35} \ge x + 2\sqrt{6x - 7}$.
3. $2x + x\sqrt{x^2 + 2} + (x + 1)\sqrt{x^2 + 2x + 3} + 1 > 0$.
4. $(x - 1)\sqrt{x^2 - 2x + 3} + x\sqrt{x^2 + 2} > 1 - 2x$.
5. $2\sqrt{\dfrac{x^2 + x + 1}{x + 4}} + x^2 < 2\left(\dfrac{1}{\sqrt{x^2 + 1}} + 2\right)$.
6. $2x^3 - 8x^2 - 16x + 73 < \sqrt{7x - 12} + \sqrt{9x - 11}$.
7. $(\sqrt{x + 1} + \sqrt{x + 5})(\sqrt{2x - 3} - 3) \le 4$.
8. $8x^3 - 20x^2 + 18x - 5 < \sqrt[3]{8x^2 - 10x + 3}$.
9. $\sqrt{-4x^2 + 8x + 5} \le x^2 - 4\left(1 - \dfrac{6\sqrt{5}}{5}\right)x + \dfrac{36 - 9\sqrt{5}}{5}$.
10. $2x - 3 \ge \sqrt{8x^2 - 20x + 16} - \sqrt{2x - 1}$.
