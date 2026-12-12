---
layout: thtt_article
title: "Giải phương trình, hệ phương trình bằng phép biến đổi hệ quả"
slug: 07-giai-phuong-trinh-he-phuong-trinh-bang-phep-bien-doi-he-qua
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
author: "Cao Hải Vân (GV THPT Nguyễn Chí Thanh, Pleiku, Gia Lai)"
issue: 466
month: "04"
year: 2016
magazine_pages: "10–12"
pages: [12, 13, 14]
lang: vi
permalink: /thtt/466/07-giai-phuong-trinh-he-phuong-trinh-bang-phep-bien-doi-he-qua/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/photos/header-thptqg.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia">
</figure>

Trong quá trình giải toán, các phép biến đổi tương đương thường được học sinh ưu tiên. Tuy nhiên, bên cạnh các điều kiện kèm theo nhiều hơn thì có khi phép biến đổi tương đương không phải lúc nào cũng là hướng đi đúng đắn. Trong các trường hợp như vậy thì phép biến đổi hệ quả lại được xem như là một hướng đi tích cực có thể giải quyết được bài toán.

Một số lưu ý trong giải phương trình, hệ phương trình bằng phép biến đổi hệ quả:

i) Phương trình hệ quả có thể chứa một số nghiệm *ngoại lai*. Do đó khi giải xong phương trình, hệ phương trình bằng phép biến đổi hệ quả thì bắt buộc ta phải thử lại nghiệm để loại những nghiệm không là nghiệm của phương trình, hệ phương trình ban đầu.

ii) Cho hai phương trình: $f(x) = g(x)$ $(1)$ và $f_1(x) = g_1(x)$ $(2)$ và giả sử $(2)$ là phương trình hệ quả của $(1)$. Khi đó:

- Nếu $(2)$ vô nghiệm thì $(1)$ vô nghiệm.
- Nếu $(1)$ có $n$ nghiệm phân biệt và $(2)$ có $n$ nghiệm phân biệt thì $(1) \Leftrightarrow (2)$.

Sau đây tôi xin trao đổi với bạn đọc một số bài toán mà có thể phép biến đổi tương đương không hoặc khó giải quyết được nhưng phép biến đổi hệ quả lại giúp chúng ta giải quyết nó một cách khá dễ dàng.

### Thí dụ 1
Giải phương trình:

$$\sqrt{4x + 5} + \sqrt{3x + 1} = \sqrt{2x + 7} + \sqrt{x + 3}.$$

*Phân tích.* Rõ ràng với $x \ge -\dfrac{1}{3}$ ta nhận thấy cả hai vế đều dương. Do đó bình phương hai vế phương trình đã cho ta thu được phương trình tương đương sau:

$$7x + 6 + 2\sqrt{(4x + 5)(3x + 1)} = 3x + 10 + 2\sqrt{(2x + 7)(x + 3)}$$

$$\Leftrightarrow 2x - 2 + \sqrt{(4x + 5)(3x + 1)} = \sqrt{(2x + 7)(x + 3)}.$$

Câu hỏi đặt ra "Bước tiếp theo lại bình phương hai vế lên chăng?". Tất nhiên chúng ta sẽ hình dung được một phương trình rất phức tạp sau khi tiếp tục bình phương hai vế của phương trình này.

Nếu chúng ta để ý kỹ hơn thì sẽ rút ra được một nhận xét quan trọng sau:

$$(\sqrt{4x + 5})^2 + (\sqrt{x + 3})^2 = (\sqrt{2x + 7})^2 + (\sqrt{3x + 1})^2.$$

Chính vì thế ta có thể biến đổi phương trình đã cho về dạng: $\sqrt{4x + 5} - \sqrt{x + 3} = \sqrt{2x + 7} - \sqrt{3x + 1}$. Sau khi bình phương hai vế ta thu được một phương trình khá đơn giản như sau:

$$\sqrt{(4x + 5)(x + 3)} = \sqrt{(2x + 7)(3x + 1)}.$$

Đến đây tiếp tục bình phương hai vế thêm lần nữa ta sẽ thu được một phương trình bậc hai và coi như bài toán đã giải xong.

**Lời giải.** ĐK: $x \ge -\dfrac{1}{3}$. Khi đó phương trình đã cho tương đương với phương trình:

$$\sqrt{4x + 5} - \sqrt{x + 3} = \sqrt{2x + 7} - \sqrt{3x + 1}$$

$$\Rightarrow (\sqrt{4x + 5} - \sqrt{x + 3})^2 = (\sqrt{2x + 7} - \sqrt{3x + 1})^2$$

$$\Rightarrow \sqrt{(4x + 5)(x + 3)} = \sqrt{(2x + 7)(3x + 1)}$$

$$\Rightarrow x^2 + 3x - 4 = 0 \Rightarrow \left[\begin{array}{l} x = 1 \\ x = -4 \end{array}\right.$$

Đối chiếu với điều kiện và thử lại ta thấy $x = 1$ thỏa mãn phương trình. Vậy phương trình đã cho có nghiệm duy nhất $x = 1$.

### Thí dụ 2
Giải phương trình:

$$\sqrt{2x^2 - 1} + \sqrt{x^2 - 3x - 2} = \sqrt{2x^2 + 2x + 3} + \sqrt{x^2 - x + 2}.$$

*Phân tích.* Ta cũng dễ nhận thấy cả hai vế đều không âm, do đó bình phương hai vế ta sẽ thu được phương trình tương đương như sau:

$$\sqrt{(2x^2 - 1)(x^2 - 3x - 2)} = 2x + 4 + \sqrt{(2x^2 + 2x + 3)(x^2 - x + 2)}.$$

Đến đây người học sẽ gặp khó khăn vì nếu tiếp tục bình phương hai vế thì bài toán sẽ phức tạp hơn. Chúng ta để ý rằng:

$$(\sqrt{2x^2 - 1})^2 + (\sqrt{x^2 - x + 2})^2 = (\sqrt{x^2 - 3x - 2})^2 + (\sqrt{2x^2 + 2x + 3})^2.$$

Vì vậy, nếu phương trình đã cho được viết dưới dạng sau:

$$\sqrt{2x^2 - 1} - \sqrt{x^2 - x + 2} = \sqrt{2x^2 + 2x + 3} - \sqrt{x^2 - 3x - 2},$$

bình phương hai vế thì bài toán sẽ giải được dễ dàng. Tuy nhiên cần lưu ý rằng với phép biến đổi này ta chỉ thu được phương trình hệ quả.

**Lời giải.** ĐK: $\begin{cases} 2x^2 - 1 \ge 0 \\ x^2 - 3x - 2 \ge 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x \le -\dfrac{1}{\sqrt{2}} \\ x \ge \dfrac{3 + \sqrt{17}}{2} \end{array}\right.$.

Phương trình đã cho được viết lại:

$$\sqrt{2x^2 - 1} - \sqrt{x^2 - x + 2} = \sqrt{2x^2 + 2x + 3} - \sqrt{x^2 - 3x - 2}$$

$$\Rightarrow \sqrt{(2x^2 - 1)(x^2 - x + 2)} = \sqrt{(2x^2 + 2x + 3)(x^2 - 3x - 2)}$$

$$\Rightarrow (2x^2 - 1)(x^2 - x + 2) = (2x^2 + 2x + 3)(x^2 - 3x - 2)$$

$$\Rightarrow x^3 + 5x^2 + 7x + 2 = 0$$

$$\Rightarrow (x + 2)(x^2 + 3x + 1) = 0 \Rightarrow \left[\begin{array}{l} x = -2 \\ x = \dfrac{-3 \pm \sqrt{5}}{2} \end{array}\right.$$

Thử lại ta thấy chỉ $x = -2$ thỏa mãn phương trình đã cho. Do đó phương trình có nghiệm duy nhất $x = -2$.

### Thí dụ 3
Giải phương trình:

$$\sqrt{4x^2 - 1} + \sqrt{x} = \sqrt{2x^2 - x} + \sqrt{2x + 1}.$$

*Phân tích.* Ta có các nhận xét sau:

$$(\sqrt{4x^2 - 1})^2 + (\sqrt{2x + 1})^2 = 4x^2 + 2x \quad \text{và} \quad (\sqrt{2x^2 - x})^2 + (\sqrt{x})^2 = 2x^2.$$

Chính vì lẽ đó mà ta sẽ đưa ra ý tưởng biến đổi phương trình đã cho về phương trình $\sqrt{4x^2 - 1} - \sqrt{2x + 1} = \sqrt{2x^2 - x} - \sqrt{x}$ rồi giải phương trình này theo phép biến đổi hệ quả.

**Lời giải.** Với $x \ge \dfrac{1}{2}$ thì phương trình đã cho tương đương với phương trình:

$$\sqrt{4x^2 - 1} - \sqrt{2x + 1} = \sqrt{2x^2 - x} - \sqrt{x}$$

$$\Rightarrow (\sqrt{4x^2 - 1} - \sqrt{2x + 1})^2 = (\sqrt{2x^2 - x} - \sqrt{x})^2$$

$$\Rightarrow 4x^2 + 2x - 2\sqrt{(4x^2 - 1)(2x + 1)} = 2x^2 - 2\sqrt{x(2x^2 - x)}$$

$$\Rightarrow x^2 + x - (x + 1)\sqrt{2x - 1} = 0$$

$$\Rightarrow (x + 1)(x - \sqrt{2x - 1}) = 0$$

$$\Rightarrow x - \sqrt{2x - 1} = 0 \Rightarrow x^2 = 2x - 1 \Rightarrow x = 1.$$

Thay $x = 1$ vào phương trình ta thấy thỏa mãn. Do đó phương trình đã cho có nghiệm duy nhất $x = 1$.

### Thí dụ 4
Giải hệ phương trình:

$$\begin{cases} \sqrt{3x + y} + \sqrt{x + y} = 2 \\ \sqrt{x + y} + x - y = 1 \end{cases}$$

*Phân tích.* Nhìn vào phương trình thứ nhất với điều kiện để phương trình có nghĩa, bình phương hai vế ta thu được phương trình tương đương. Tuy nhiên nếu làm như vậy thì bài toán lại phức tạp hơn. Thay vì như vậy, ta chuyển $\sqrt{x + y}$ sang vế phải rồi bình phương hai vế thì ta sẽ có được một phương trình đơn giản hơn.

**Lời giải.** ĐK: $\begin{cases} 3x + y \ge 0 \\ x + y \ge 0 \end{cases}$. Khi đó hệ phương trình đã cho tương đương với:

$$\begin{cases} \sqrt{3x + y} = 2 - \sqrt{x + y} \\ \sqrt{x + y} + x - y = 1 \end{cases} \Rightarrow \begin{cases} (\sqrt{3x + y})^2 = (2 - \sqrt{x + y})^2 \\ \sqrt{x + y} + x - y = 1 \end{cases}$$

$$\Rightarrow \begin{cases} 2x - 4 = -4\sqrt{x + y} \\ \sqrt{x + y} = 1 - x + y \end{cases} \Rightarrow \begin{cases} 2x - 4 = -4(1 - x + y) \\ \sqrt{x + y} = 1 - x + y \end{cases}$$

$$\Rightarrow \begin{cases} x = 2y \\ \sqrt{x + y} = 1 - x + y \end{cases} \Rightarrow \begin{cases} x = 5 + \sqrt{21} \\ y = \dfrac{5 + \sqrt{21}}{2} \end{cases} \text{ hoặc } \begin{cases} x = 5 - \sqrt{21} \\ y = \dfrac{5 - \sqrt{21}}{2} \end{cases}.$$

Thử lại ta thấy nghiệm $\left(5 - \sqrt{21}; \dfrac{5 - \sqrt{21}}{2}\right)$ thỏa mãn hệ phương trình ban đầu. Do vậy hệ có nghiệm duy nhất là $\left(5 - \sqrt{21}; \dfrac{5 - \sqrt{21}}{2}\right)$.

### Thí dụ 5
*(Đề thi thử ĐH lần 4 THPT chuyên Vĩnh Phúc năm 2013)* Giải hệ phương trình:

$$\begin{cases} \sqrt{2x + y + 1} - \sqrt{x + y} = 1 \\ 3x + 2y = 4 \end{cases}$$

*Phân tích.* Chúng ta dễ nhận thấy rằng $(\sqrt{2x + y + 1})^2 + (\sqrt{x + y})^2 = 3x + 2y + 1$, nếu kết hợp với phương trình thứ hai thì bài toán sẽ trở nên đơn giản hơn thay vì chuyển vế phương trình thứ nhất rồi bình phương hai vế.

**Lời giải.** ĐK: $\begin{cases} 2x + y + 1 \ge 0 \\ x + y \ge 0 \end{cases}$. Bình phương hai vế phương trình thứ nhất ta thu được hệ sau:

$$\begin{cases} 3x + 2y + 1 - 2\sqrt{(2x + y + 1)(x + y)} = 1 \\ 3x + 2y = 4 \end{cases} \Rightarrow \begin{cases} \sqrt{(2x + y + 1)(x + y)} = 2 \\ 3x + 2y = 4 \end{cases}$$

$$\Rightarrow \begin{cases} (2x + y + 1)(x + y) = 4 \\ 3x + 2y = 4 \end{cases} \Rightarrow \begin{cases} (4 - x - y + 1)(x + y) = 4 \\ 3x + 2y = 4 \end{cases}$$

$$\Rightarrow \begin{cases} \left[\begin{array}{l} x + y = 1 \\ x + y = 4 \end{array}\right. \\ 3x + 2y = 4 \end{cases} \Rightarrow \begin{cases} x = 2 \\ y = -1 \end{cases} \text{ hoặc } \begin{cases} x = -4 \\ y = 8 \end{cases}.$$

Thử lại ta thấy $(2; -1)$ thỏa mãn. Do vậy hệ đã cho có nghiệm duy nhất $(2; -1)$.

### Thí dụ 6
*(Đề thi thử ĐH lần 1 THPT chuyên Lam Sơn).* Giải hệ phương trình:

$$\begin{cases} \sqrt{x + \sqrt{y}} - \sqrt{x - \sqrt{y}} = \sqrt{4x - y} \\ \sqrt{x^2 - 9} = 3\sqrt{y - 3x + 3} - 2 \end{cases}.$$

*Phân tích.* Khi bình phương hai vế của phương trình thứ nhất thì vế trái sẽ có những thuận lợi chúng ta dễ nhận thấy:

$$(\sqrt{x + \sqrt{y}})^2 + (\sqrt{x - \sqrt{y}})^2 = 2x \quad \text{và} \quad 2\sqrt{x + \sqrt{y}}\sqrt{x - \sqrt{y}} = 2\sqrt{x^2 - y}.$$

Do đó, bài này chúng ta có thể giải bằng phép biến đổi hệ quả như sau:

**Lời giải.** ĐK: $\begin{cases} x \ge 3, y \ge 0 \\ \dfrac{y}{4} \le x \le \dfrac{y + 3}{3} \\ x \ge \sqrt{y} \end{cases}$.

Từ phương trình thứ nhất ta thu được phương trình hệ quả sau: $y - 2x = 2\sqrt{x^2 - y}$

$$\Rightarrow y^2 - 4xy + 4y = 0 \Rightarrow \left[\begin{array}{l} y = 0 \\ y = 4x - 4 \end{array}\right.$$

Thay $y = 0$ vào phương trình thứ hai ta thấy phương trình này vô nghiệm.

Thay $y = 4x - 4$ vào phương trình thứ hai ta có phương trình: $\sqrt{x^2 - 9} = 3\sqrt{x - 1} - 2$

$$\Rightarrow \sqrt{x^2 - 9} - (x - 1) = 3\sqrt{x - 1} - (x + 1)$$

$$\Rightarrow \frac{2(x - 5)}{\sqrt{x^2 - 9} + (x - 1)} = \frac{-x^2 + 7x - 10}{3\sqrt{x - 1} + (x + 1)}$$

$$\Rightarrow \left[\begin{array}{l} x - 5 = 0 \\ \dfrac{2}{\sqrt{x^2 - 9} + x - 1} = \dfrac{-(x - 2)}{3\sqrt{x - 1} + x + 1} \end{array}\right.$$

Rõ ràng với $x \ge 3$ thì phương trình $\dfrac{2}{\sqrt{x^2 - 9} + x - 1} = \dfrac{-(x - 2)}{3\sqrt{x - 1} + x + 1}$ vô nghiệm.

Với $x = 5$ ta có $y = 16$. Thử lại ta thấy $(5; 16)$ thỏa mãn hệ phương trình ban đầu. Vậy hệ đã cho có nghiệm duy nhất $(5; 16)$.

## Bài tập luyện tập

Giải các phương trình và hệ phương trình sau:

1. $\sqrt{x + 3} + \sqrt{3x + 1} = \sqrt{2x + 2} + 2\sqrt{x}$
2. $\sqrt{2x^2 + x + 9} + \sqrt{2x^2 - x + 1} = x + 4$
3. $\begin{cases} \sqrt{x^2 - x - 4y} = y - x \\ \sqrt{x + y} + \sqrt{x - y} - \sqrt{x^2 - y^2} = 1 \end{cases}$
4. $\begin{cases} 3\sqrt{xy + x - y^2 - y} + x = 5y + 4 \\ \sqrt{4y^2 - x - 2} + \sqrt{y - 1} = x - 1 \end{cases}$
5. $\begin{cases} (x^2 - y + 2)\left(\sqrt{(x^2 + 9)(y + 7)} - 15\right) = 0 \\ \sqrt{x^2 + 9} + \sqrt{y + 7} = 8 \end{cases}$
6. $\begin{cases} \sqrt{x + 1} + \sqrt{y} = \dfrac{13}{2} \\ \sqrt{x - 2} + \sqrt{y - 3} = \dfrac{11}{2} \end{cases}$
