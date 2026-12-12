---
layout: thtt_article
title: "Đồng bậc hóa trong chứng minh bất đẳng thức"
slug: "dong-bac-hoa-trong-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Vũ Nguyên Duy (GV THPT chuyên Huỳnh Mẫn Đạt, An Giang) – Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 586
month: 4
year: 2026
magazine_pages: "35–38"
pages: "35–38"
lang: vi
permalink: /thtt/586/dong-bac-hoa-trong-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## 1. Giới thiệu

Đồng bậc hóa trong chứng minh bất đẳng thức là một kỹ thuật biến đổi một bất đẳng thức sao cho các vế của bất đẳng thức đều trở thành các biểu thức đồng bậc, tức là các biểu thức có cùng bậc trong các biến, thường bằng cách nhân thêm các biểu thức thích hợp hoặc thay đổi biến. Việc đồng bậc hóa trong bất đẳng thức sẽ giúp ta dễ so sánh hai vế của bất đẳng thức bằng cách so sánh trực tiếp các hệ số hoặc dùng các kỹ thuật như so sánh từng bậc, lấy hiệu hai vế, hoặc đưa về việc chứng minh các biểu thức không âm.

Mục đích của đồng bậc hóa là tạo nên bất đẳng thức trở nên "đẹp hơn", có tính đối xứng, dễ áp dụng các kỹ thuật như: Bất đẳng thức Cauchy, bất đẳng thức Schwarz, đặc biệt là bất đẳng thức Schur. Hơn nữa, nó còn cho phép chuẩn hóa bài toán để đưa về bất đẳng thức mới.

Bài viết được chia thành hai phần:
- Phần 1 trình bày các bất đẳng thức dạng phân thức.
- Phần 2 trình bày các bất đẳng thức dạng đa thức.

## 2. Các bài toán

### 2.1. Dạng phân thức

**Bài toán 1.** *Cho $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng*

$$\frac{x}{\sqrt{x^2 + 1}} + \frac{y}{\sqrt{y^2 + 1}} + \frac{z}{\sqrt{z^2 + 1}} \le \frac{3}{2}.$$

*Phân tích.* Chú ý rằng $x^2 + 1 = x^2 + xy + yz + zx = x(x + y) + z(x + y) = (x + y)(x + z)$. Khi đó, mỗi số hạng ở vế trái của bất đẳng thức là một biểu thức đồng bậc.

**Lời giải.** Ta thay số $1$ trong biểu thức dưới dấu căn bằng $xy + yz + zx$ và nhóm các số hạng trong mỗi biểu thức đó, ta đưa bất đẳng thức cần chứng minh về dạng:

$$\frac{x}{\sqrt{(x + y)(x + z)}} + \frac{y}{\sqrt{(y + z)(y + x)}} + \frac{z}{\sqrt{(z + x)(z + y)}} \le \frac{3}{2}.$$

Mỗi phân thức bên vế trái có dạng đối xứng, đồng bậc, có dạng tích. Điều này gợi ý cho chúng ta sử dụng bất đẳng thức Cauchy, cụ thể:

$$\frac{x}{\sqrt{(x + y)(x + z)}} \le \frac{1}{2}\left(\frac{x}{x + z} + \frac{x}{x + y}\right).$$

Suy ra:

$$\frac{x}{\sqrt{(x + y)(x + z)}} + \frac{y}{\sqrt{(y + z)(y + x)}} + \frac{z}{\sqrt{(z + x)(z + y)}} \le \frac{1}{2}\left(\frac{x + z}{x + z} + \frac{x + y}{x + y} + \frac{y + z}{y + z}\right) = \frac{3}{2}.$$

**Bài toán 2.** *Cho $x, y, z$ là các số thực dương thỏa mãn điều kiện $x + y + z = 1$. Chứng minh rằng*

$$\frac{xy}{\sqrt{z + xy}} + \frac{yz}{\sqrt{x + yz}} + \frac{zx}{\sqrt{y + zx}} \le \frac{1}{2}.$$

*Phân tích.* Ta nhận thấy biểu thức trong căn bậc hai không đồng bậc $2$. Từ giả thiết của bài toán, ta thử đưa về đồng bậc. Ta có: $z + xy = z(x + y + z) + xy = (z + x)(z + y)$.

**Lời giải.** Gọi $L$ là vế trái của bất đẳng thức. Sử dụng bất đẳng thức Cauchy, ta có:

$$\frac{xy}{\sqrt{z + xy}} = \frac{xy}{\sqrt{(z + x)(z + y)}} \le \frac{xy}{2}\left(\frac{1}{z + x} + \frac{1}{z + y}\right).$$

Tương tự, ta thu được hai bất đẳng thức:

$$\frac{yz}{\sqrt{x + yz}} \le \frac{yz}{2}\left(\frac{1}{x + y} + \frac{1}{x + z}\right), \qquad \frac{xz}{\sqrt{y + xz}} \le \frac{xz}{2}\left(\frac{1}{x + y} + \frac{1}{y + z}\right).$$

Cộng ba bất đẳng thức cùng chiều vừa thu được và chú ý rằng

$$\frac{xy}{2}\left(\frac{1}{z + x} + \frac{1}{z + y}\right) + \frac{yz}{2}\left(\frac{1}{x + y} + \frac{1}{x + z}\right) + \frac{xz}{2}\left(\frac{1}{x + y} + \frac{1}{y + z}\right) = \frac{1}{2}.$$

Từ đó suy ra $L \le \dfrac{1}{2}$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{1}{3}$. Phép chứng minh hoàn tất.

**Bài toán 3.** *Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 1$. Tìm giá trị lớn nhất của biểu thức*

$$P = \sqrt{a^2 + abc} + \sqrt{b^2 + abc} + \sqrt{c^2 + abc} + 9\sqrt{abc}.$$

*Phân tích.* Viết lại các biểu thức trong căn bậc hai dưới dạng đồng bậc $3$, cụ thể $a^2 + abc = a^2(a + b + c) + abc = a(a + b)(a + c)$.

**Lời giải.** Sử dụng bất đẳng thức Cauchy, ta có:

$$\sqrt{a^2 + abc} = \sqrt{a(a + b)(a + c)} \le \frac{\sqrt{a}(a + b + a + c)}{2} = \frac{\sqrt{a}(a + 1)}{2}.$$

Chứng minh tương tự, ta nhận được $\sqrt{b^2 + abc} \le \dfrac{\sqrt{b}(b + 1)}{2}$ và $\sqrt{c^2 + abc} \le \dfrac{\sqrt{c}(c + 1)}{2}$.

Do đó:

$$\sqrt{a^2 + abc} + \sqrt{b^2 + abc} + \sqrt{c^2 + abc} \le \frac{\sqrt{a}(a + 1)}{2} + \frac{\sqrt{b}(b + 1)}{2} + \frac{\sqrt{c}(c + 1)}{2}.$$

Mặt khác, tiếp tục áp dụng bất đẳng thức Cauchy, ta có:

$$\frac{\sqrt{a}(a + 1)}{2} + \sqrt{abc} = \sqrt{a}\left(\frac{a + 1}{2} + \sqrt{bc}\right) \le \sqrt{a}\left(\frac{a + 1}{2} + \frac{b + c}{2}\right) = \sqrt{a}\left(\frac{a + b + c + 1}{2}\right) = \sqrt{a}.$$

Chứng minh tương tự, ta cũng có được $\dfrac{\sqrt{b}(b + 1)}{2} + \sqrt{abc} \le \sqrt{b}$ và $\dfrac{\sqrt{c}(c + 1)}{2} + \sqrt{abc} \le \sqrt{c}$.

Suy ra: $\sqrt{a^2 + abc} + \sqrt{b^2 + abc} + \sqrt{c^2 + abc} + 9\sqrt{abc} \le \sqrt{a} + \sqrt{b} + \sqrt{c} + 6\sqrt{abc}$.

Mặt khác $\sqrt{a} + \sqrt{b} + \sqrt{c} \le \sqrt{3(a + b + c)} = \sqrt{3}$ và $6\sqrt{abc} \le 6\sqrt{\left(\dfrac{a + b + c}{3}\right)^3} = \dfrac{2}{\sqrt{3}}$, dẫn đến:

$$\sqrt{a^2 + abc} + \sqrt{b^2 + abc} + \sqrt{c^2 + abc} + 9\sqrt{abc} \le \sqrt{3} + \frac{2}{\sqrt{3}} = \frac{5\sqrt{3}}{3}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{1}{3}$. Do đó, giá trị lớn nhất của $P$ là $\dfrac{5\sqrt{3}}{3}$.

**Bài toán 4 (JBMO TST 2024).** *Cho $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng*

$$\frac{1}{\sqrt{1 + x^2} - x} + \frac{1}{\sqrt{1 + y^2} - y} + \frac{1}{\sqrt{1 + z^2} - z} \le \frac{1}{xyz}.$$

**Lời giải.** Chú ý rằng

$$\frac{1}{\sqrt{1 + x^2} - x} = \sqrt{1 + x^2} + x = \sqrt{xy + yz + zx + x^2} + x = \sqrt{(x + y)(x + z)} + x.$$

Áp dụng BĐT Cauchy, ta có:

$$\sqrt{(x + y)(x + z)} + x \le \frac{x + y + x + z}{2} + x = 2x + \frac{y + z}{2}.$$

Từ đó suy ra:

$$\frac{1}{\sqrt{1 + x^2} - x} + \frac{1}{\sqrt{1 + y^2} - y} + \frac{1}{\sqrt{1 + z^2} - z} \le 3(x + y + z).$$

Từ bất đẳng thức quen thuộc dạng $(ab + bc + ca)^2 \ge 3abc(a + b + c)$ với mọi số thực $a, b, c$, ta có:

$$3xyz(x + y + z) \le (xy + yz + zx)^2 = 1 \quad \text{hay} \quad 3(x + y + z) \le \frac{1}{xyz}.$$

Bất đẳng thức ban đầu đã được giải quyết.

#### Bài tập (phần 2.1)

- **Bài 1.** Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 2016$. Tìm giá trị lớn nhất của biểu thức

$$P = \frac{a}{a + \sqrt{2016a + bc}} + \frac{b}{b + \sqrt{2016b + ca}} + \frac{c}{c + \sqrt{2016c + ab}}.$$

- **Bài 2.** Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 3$. Chứng minh rằng

$$\frac{bc}{\sqrt{a^2 + 3}} + \frac{ca}{\sqrt{b^2 + 3}} + \frac{ab}{\sqrt{c^2 + 3}} \le \frac{3}{2}.$$

- **Bài 3.** Cho $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 3$. Chứng minh rằng

$$\frac{1}{\sqrt{x^2 + 3}} + \frac{1}{\sqrt{y^2 + 3}} + \frac{1}{\sqrt{z^2 + 3}} \ge \frac{90}{11(x + y + z) + 27}.$$

### 2.2. Dạng đa thức

Bất đẳng thức dạng đa thức ba biến xuất hiện nhiều trong các kì thi vì chúng thường có độ phức tạp vừa đủ để rèn luyện tư duy toán học, phân loại học sinh và dễ áp dụng nhiều kỹ thuật chứng minh quen thuộc, đặc biệt là sử dụng bất đẳng thức Schur.

**Bài toán 5 (Crux Problem 4975).** *Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $ab + bc + ca = 1$. Chứng minh rằng*

$$a^2 + b^2 + c^2 + 3abc(a + b + c) \ge 2.$$

*Phân tích.* Bậc cao nhất của số hạng ở vế trái trong bất đẳng thức là $4$. Do đó, chúng ta cần sử dụng giả thiết để đưa bất đẳng thức về dạng đồng bậc $4$ ở tất cả các số hạng của hai vế.

**Lời giải.** Ta viết bất đẳng thức cần chứng minh về dạng:

$$(a^2 + b^2 + c^2)(ab + bc + ca) + 3abc(a + b + c) \ge 2(ab + bc + ca)^2.$$

Biến đổi bất đẳng thức trên về dạng tương đương, ta nhận được:

$$ab(a^2 + b^2) + bc(b^2 + c^2) + ca(c^2 + a^2) \ge 2a^2b^2 + 2b^2c^2 + 2c^2a^2.$$

Bất đẳng thức cuối là hiển nhiên vì $xy(x^2 + y^2) \ge xy \cdot 2xy = 2x^2y^2$, với mọi số thực dương $x, y$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{\sqrt{3}}{3}$.

**Bài toán 6 (J693, Mathematical Reflections).** *Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 3abc$. Chứng minh rằng*

$$a^2 + b^2 + c^2 + 3 \ge 2(ab + bc + ca).$$

*Phân tích.* Bậc cao nhất của các số hạng trong bất đẳng thức là $2$. Điều này gợi ý chúng ta đưa về dạng đồng bậc là $2$ (hoặc cao hơn sau khi biến đổi đại số).

**Lời giải.** Ta viết lại bất đẳng thức dưới dạng

$$a^2 + b^2 + c^2 + \frac{9abc}{a + b + c} \ge 2(ab + bc + ca) \Leftrightarrow (a + b + c)(a^2 + b^2 + c^2) + 9abc \ge 2(a + b + c)(ab + bc + ca).$$

Sau khi khai triển và thu gọn, ta đưa bất đẳng thức về dạng:

$$a^3 + b^3 + c^3 + 3abc \ge ab(a + b) + bc(b + c) + ca(c + a) \Leftrightarrow \sum_{\text{cyc}} a(a - b)(a - c) \ge 0.$$

Bất đẳng thức cuối cùng là bất đẳng thức Schur bậc $3$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

**Bài toán 7 (J694, Mathematical Reflections).** *Cho $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 12$. Chứng minh rằng*

$$\sqrt{(4x + y + z)(x + y)(y + z)(z + x)} \ge 2\sqrt{3}(2x + y + z).$$

*Phân tích.* Đây là một bài toán khá thú vị khi hệ số của các biến không đồng đều, điều này khiến chúng ta có chút lúng túng trong định hướng tiếp cận bài toán.

**Lời giải.** Bình phương hai vế của bất đẳng thức, ta đưa bất đẳng thức về dạng

$$(4x + y + z)(x + y)(y + z)(z + x) \ge 12(2x + y + z)^2.$$

Bất đẳng thức trên rõ ràng chưa đồng bậc, vế trái có bậc $4$, trong khi vế phải chỉ bậc $2$. Chú ý $xy + yz + zx = 12$ nên ta tiếp tục chuyển bất đẳng thức trên về dạng đồng bậc $4$:

$$(4x + y + z)(x + y)(y + z)(z + x) \ge (xy + yz + zx)(2x + y + z)^2.$$

Sau khi khai triển và rút gọn, ta đưa về dạng: $x^2z^2 + x^2y^2 - 2x^2yz \ge 0 \Leftrightarrow x^2(y - z)^2 \ge 0$.

Phép chứng minh hoàn tất. Đẳng thức xảy ra khi và chỉ khi $y = z$ và $xy + yz + zx = 12$. Ta có thể tìm bộ $(x, y, z) = (a, t, t)$, trong đó $a$ là một số thực dương và $t$ là nghiệm dương của phương trình $t^2 + 2at - 12 = 0$.

**Bài toán 8 (Crux Problem 3324).** *Cho $a, b, c$ là các số thực không âm thỏa mãn điều kiện $a^2 + b^2 + c^2 = 1$. Chứng minh rằng*

$$3 - 5(ab + bc + ca) + 6abc(a + b + c) \ge 0.$$

**Lời giải.** Sử dụng điều kiện $a^2 + b^2 + c^2 = 1$, ta viết lại bất đẳng thức dưới dạng đồng bậc $4$:

$$3(a^2 + b^2 + c^2)^2 - 5(ab + bc + ca)(a^2 + b^2 + c^2) + 6abc(a + b + c) \ge 0.$$

Biến đổi, thu gọn ta đưa về dạng:

$$3\sum_{\text{cyc}} a^4 + 6\sum_{\text{cyc}} a^2b^2 + abc\sum_{\text{cyc}} a \ge 5\sum_{\text{cyc}} ab(a^2 + b^2).$$

Từ bất đẳng thức Schur bậc $4$, có dạng $\sum_{\text{cyc}} a^2(a - b)(a - c) \ge 0$ hay $\sum_{\text{cyc}} a^4 + abc\sum_{\text{cyc}} a \ge \sum_{\text{cyc}} ab(a^2 + b^2)$, do đó ta chỉ cần chứng minh:

$$2\sum_{\text{cyc}} a^4 + 6\sum_{\text{cyc}} a^2b^2 \ge 4\sum_{\text{cyc}} ab(a^2 + b^2) \Leftrightarrow \sum_{\text{cyc}} (a - b)^4 \ge 0.$$

Bất đẳng thức được chứng minh xong. Đẳng thức xảy ra khi và chỉ khi $a = b = c = \dfrac{\sqrt{3}}{3}$.

Bài toán sau là một kết quả rất chặt, đòi hỏi nhiều bước xử lý khó và cồng kềnh trong các khâu đánh giá trung gian. Nhưng sau tất cả, chúng ta nhận được một lời giải khá hay.

**Bài toán 9 (S694, Mathematical Reflections).** *Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 3$. Chứng minh rằng*

$$a^3b + b^3c + c^3a + 9abc \le 12.$$

**Lời giải.** Sử dụng điều kiện $a + b + c = 3$, ta viết bất đẳng thức về dạng đồng bậc:

$$27(a^3b + b^3c + c^3a) + 81abc(a + b + c) \le 4(a + b + c)^4.$$

Khai triển và rút gọn, ta cần chứng minh:

$$4\sum_{\text{cyc}} a^4 + 16\sum_{\text{cyc}} a^3c + 24\sum_{\text{cyc}} a^2b^2 \ge 33abc\sum_{\text{cyc}} a + 11\sum_{\text{cyc}} a^3b.$$

Để chứng minh kết quả trên, ta chú ý kết quả quan trọng và rất chặt sau: Với mọi số thực dương $a, b, c$, ta có:

$$\sum_{\text{cyc}} a^4 + 11\sum_{\text{cyc}} a^2b^2 \ge 6abc\sum_{\text{cyc}} a + 6\sum_{\text{cyc}} a^3b.$$

Bất đẳng thức trên được suy ra từ khai triển của $\dfrac{1}{2}\sum_{\text{cyc}} (a^2 - b^2 - 2ab + 4bc - 2ca)^2 \ge 0$.

Mặt khác, sử dụng bất đẳng thức Cauchy, ta chứng minh được các đánh giá:

$$\sum_{\text{cyc}} a^4 \ge \sum_{\text{cyc}} a^3b \ge \sum_{\text{cyc}} a^2bc, \qquad \sum_{\text{cyc}} a^2b^2 \ge \sum_{\text{cyc}} a^2bc.$$

Từ các kết quả trên, ta có:

$$\begin{aligned}
4\sum_{\text{cyc}} a^4 + 16\sum_{\text{cyc}} a^3c + 24\sum_{\text{cyc}} a^2b^2 &= 2\left(\sum_{\text{cyc}} a^4 + 11\sum_{\text{cyc}} a^2b^2\right) + 2\sum_{\text{cyc}} a^4 + 16\sum_{\text{cyc}} a^3c + 2\sum_{\text{cyc}} a^2b^2 \\
&\ge 2\left(6abc\sum_{\text{cyc}} a + 6\sum_{\text{cyc}} a^3b\right) + 2\sum_{\text{cyc}} a^4 + 16\sum_{\text{cyc}} a^3c + 2\sum_{\text{cyc}} a^2b^2 \\
&= 11\sum_{\text{cyc}} a^3b + \left(\sum_{\text{cyc}} a^3b + 12abc\sum_{\text{cyc}} a + 2\sum_{\text{cyc}} a^4 + 16\sum_{\text{cyc}} a^3c + 2\sum_{\text{cyc}} a^2b^2\right) \\
&\ge 11\sum_{\text{cyc}} a^3b + 33abc\sum_{\text{cyc}} a.
\end{aligned}$$

Bất đẳng thức được chứng minh hoàn toàn.

#### Bài tập (phần 2.2)

- **Bài 1 (Crux Problem 4975).** Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $ab + bc + ca = 1$. Chứng minh rằng $a^2 + b^2 + c^2 + 3abc(a + b + c) \ge 2$.
- **Bài 2 (Crux Problem 3323).** Cho $a, b, c$ là các số thực không âm thỏa mãn điều kiện $a^2 + b^2 + c^2 = 1$. Chứng minh rằng $\sum_{\text{cyc}} (1 - 2a^2)(b - c)^2 \ge 0$.
- **Bài 3 (Crux Problem 3371).** Cho $a, b, c$ là các số thực dương thỏa mãn điều kiện $a + b + c = 1$. Chứng minh rằng, với mọi số tự nhiên $n$, ta có $a^{n+1} + b^{n+1} + c^{n+1} \ge (a^2 + b^2 + c^2)^n$.
