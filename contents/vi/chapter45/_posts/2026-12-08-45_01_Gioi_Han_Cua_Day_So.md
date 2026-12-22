---
layout: post
title: "Giới hạn của dãy số"
chapter: '45'
order: 1
lang: vi
categories:
- chapter45
lesson_type: required
excerpt: "Giới hạn hữu hạn của dãy số, giới hạn vô cực và tổng của cấp số nhân lùi vô hạn giải quyết nghịch lí Zeno."
---

Khi $n$ tăng lên $100$, $1\,000$, $1\,000\,000$, dãy số $\dfrac{1}{n}$ nhỏ dần về $0$, còn tổng $\dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8} + \ldots$ cộng mãi vô hạn bước lại không vượt quá $1$ mà tiến sát về đúng $1$! Khái niệm **giới hạn** là cánh cửa đầu tiên bước vào thế giới **Giải tích**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và tính các **giới hạn hữu hạn** cơ bản của dãy số ($\lim \dfrac{1}{n^k} = 0$, $\lim q^n = 0$ khi $\lvert q \rvert < 1$);
- tính giới hạn của phân thức $\dfrac{P(n)}{Q(n)}$ và biểu thức chứa căn bằng cách chia cho luỹ thừa bậc cao nhất của $n$ hoặc nhân liên hợp;
- tính **tổng của cấp số nhân lùi vô hạn** $S = \dfrac{u_1}{1 - q}$ ($\lvert q \rvert < 1$) và ứng dụng quy đổi số thập phân vô hạn tuần hoàn.

</div>

## Bài toán mở đầu

Vào thế kỉ V TCN, triết gia Hy Lạp Zeno đưa ra một nghịch lí nổi tiếng: để đi hết một quãng đường dài $1\text{ m}$, trước hết bạn phải đi một nửa quãng đường ($\dfrac{1}{2}\text{ m}$), sau đó đi tiếp một nửa phần còn lại ($\dfrac{1}{4}\text{ m}$), rồi một nửa phần còn lại nữa ($\dfrac{1}{8}\text{ m}$), cứ thế mãi mãi không bao giờ dứt!

Nếu xét riêng tổng quãng đường đi được sau $n$ bước đầu tiên:

$$S_n = \dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8} + \dots + \dfrac{1}{2^n} = 1 - \dfrac{1}{2^n}.$$

Số lượng bước là **vô hạn**, nhưng khi $n$ tăng lên cực lớn ($n \to +\infty$), phần còn thiếu $\dfrac{1}{2^n}$ co lại dần về $0$, khiến tổng $S_n$ tiến sát về đúng $1\text{ m}$!

**Câu hỏi:** Khi nào một dãy số $(u_n)$ có giới hạn hữu hạn, khi nào một tổng vô hạn các số dương lại hội tụ về một con số hữu hạn, và làm sao khử các dạng vô định như $\dfrac{\infty}{\infty}$ hoặc $\infty - \infty$?

## Trực giác và Khám phá

Hãy hình dung $n$ là chỉ số bước chạy ra vô tận ($n = 1, 2, 3, \dots$). Nói $\lim_{n \to +\infty} u_n = L$ nghĩa là dù bạn đặt một "vùng dung sai" nhỏ bao nhiêu quanh $L$ (chẳng hạn $\pm 0{,}0001$), thì kể từ một bước $n_0$ nào đó trở đi, mọi số hạng của dãy đều nằm gọn bên trong vùng đó.

Để tính giới hạn của một phân thức như $\dfrac{3n^2 - 5n + 1}{2n^2 + 7}$ khi $n \to +\infty$:
- Nếu thay thẳng $n \to +\infty$, cả tử và mẫu đều phình to ra vô cực ($\dfrac{\infty}{\infty}$), chưa kết luận ngay được.
- Thế nhưng khi $n = 1\,000\,000$, giá trị $3n^2 = 3 \cdot 10^{12}$ áp đảo hoàn toàn phần đuôi $-5n + 1 \approx -5 \cdot 10^6$. Chia cả tử và mẫu cho $n^2$ (luỹ thừa bậc cao nhất) giống như "đặt kính lúp" so sánh tốc độ tăng trưởng: mọi phần đuôi $\dfrac{5}{n}, \dfrac{1}{n^2}, \dfrac{7}{n^2}$ đều tan biến về $0$, chỉ còn lại tỉ số hệ số bậc cao nhất $\dfrac{3}{2}$!

Tương tự, với hàm mũ như $3^n$ và $5^n$, cơ số lớn hơn ($5^n$) tăng nhanh vượt trội khi $n \to +\infty$, khiến $\left(\dfrac{3}{5}\right)^n \to 0$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Giới hạn hữu hạn và giới hạn vô cực).**
- Dãy số $(u_n)$ có **giới hạn là $0$** khi $n \to +\infty$ (kí hiệu $\lim_{n \to +\infty} u_n = 0$ hoặc $\lim u_n = 0$) nếu $\lvert u_n \rvert$ có thể nhỏ hơn một số dương bé tuỳ ý, kể từ một số hạng nào đó trở đi.
- Dãy số $(u_n)$ có **giới hạn là $L$** ($\lim u_n = L$) nếu $\lim (u_n - L) = 0$.
- Dãy số $(u_n)$ có **giới hạn $+\infty$** ($\lim u_n = +\infty$) nếu $u_n$ lớn hơn một số dương bất kì, kể từ một số hạng nào đó trở đi. Ta viết $\lim u_n = -\infty$ nếu $\lim (-u_n) = +\infty$.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Các giới hạn cơ bản và phép toán).**
- **Giới hạn đặc biệt:**
  - $\lim \dfrac{c}{n^k} = 0$ ($k \in \mathbb{N}^*$, $c$ là hằng số); $\quad \lim c = c$.
  - $\lim q^n = 0$ nếu $\lvert q \rvert < 1$; $\quad \lim q^n = +\infty$ nếu $q > 1$.
  - $\lim n^k = +\infty$ ($k \in \mathbb{N}^*$).
- **Phép toán trên giới hạn hữu hạn:** Nếu $\lim u_n = a$ và $\lim v_n = b$, thì:
  - $\lim (u_n \pm v_n) = a \pm b$; $\quad \lim (u_n \cdot v_n) = a \cdot b$;
  - $\lim \dfrac{u_n}{v_n} = \dfrac{a}{b}$ (với $b \neq 0$); $\quad \lim \sqrt{u_n} = \sqrt{a}$ (với $u_n \ge 0, a \ge 0$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tổng của cấp số nhân lùi vô hạn).** Cấp số nhân vô hạn $(u_n)$ có công bội $q$ thỏa mãn $\lvert q \rvert < 1$ được gọi là **cấp số nhân lùi vô hạn**, và tổng của nó là:

$$S = u_1 + u_2 + u_3 + \ldots = \dfrac{u_1}{1 - q}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Lấy giới hạn của một tổng có số lượng số hạng tăng ra vô hạn:** Không được viết $\lim \left(\dfrac{1}{n} + \dfrac{1}{n} + \dots + \dfrac{1}{n}\right) = 0 + 0 + \dots + 0 = 0$ khi có tới $n$ số hạng! Thực tế tổng đó bằng $n \cdot \dfrac{1}{n} = 1$, nên giới hạn bằng $1$.
2. **Dùng công thức $S = \dfrac{u_1}{1 - q}$ khi $\lvert q \rvert \ge 1$:** Công thức chỉ đúng khi $\lvert q \rvert < 1$. Nếu $q = 2$, tổng $1 + 2 + 4 + 8 + \dots$ tiến ra $+\infty$, không thể thay vào để ra $\dfrac{1}{1 - 2} = -1$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giới hạn phân thức hữu tỉ).** Tính $\lim \dfrac{3n^2 - 5n + 1}{2n^2 + 7}$.

*Lời giải.*
Chia cả tử và mẫu cho $n^2$ (luỹ thừa bậc cao nhất của $n$):

$$\lim \dfrac{3n^2 - 5n + 1}{2n^2 + 7} = \lim \dfrac{3 - \dfrac{5}{n} + \dfrac{1}{n^2}}{2 + \dfrac{7}{n^2}} = \dfrac{3 - 0 + 0}{2 + 0} = \dfrac{3}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khử dạng vô định $\infty - \infty$ bằng liên hợp).** Tính $\lim \left(\sqrt{n^2 + 3n} - n\right)$.

*Lời giải.*
Đây là dạng vô định $\infty - \infty$. Nhân và chia với biểu thức liên hợp $\sqrt{n^2 + 3n} + n$:

$$\lim \left(\sqrt{n^2 + 3n} - n\right) = \lim \dfrac{(n^2 + 3n) - n^2}{\sqrt{n^2 + 3n} + n} = \lim \dfrac{3n}{\sqrt{n^2 + 3n} + n}.$$

Chia cả tử và mẫu cho $n > 0$ (đưa $n$ vào trong căn thành $n^2$):

$$= \lim \dfrac{3}{\sqrt{1 + \dfrac{3}{n}} + 1} = \dfrac{3}{\sqrt{1 + 0} + 1} = \dfrac{3}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Giới hạn dãy số mũ và nghịch lí Zeno).**
1. Tính $\lim \dfrac{4^n - 2 \cdot 3^n}{2 \cdot 4^n + 1}$.
2. Tính tổng $S = \dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8} + \ldots + \dfrac{1}{2^n} + \ldots$

*Lời giải.*
1. Chia cả tử và mẫu cho $4^n$ (cơ số lớn nhất):

   $$\lim \dfrac{4^n - 2 \cdot 3^n}{2 \cdot 4^n + 1} = \lim \dfrac{1 - 2\left(\dfrac{3}{4}\right)^n}{2 + \left(\dfrac{1}{4}\right)^n} = \dfrac{1 - 0}{2 + 0} = \dfrac{1}{2}.$$

2. Đây là cấp số nhân lùi vô hạn với $u_1 = \dfrac{1}{2}$ và $q = \dfrac{1}{2}$ ($\lvert q \rvert < 1$), nên:

   $$S = \dfrac{1/2}{1 - 1/2} = 1.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Đổi số thập phân vô hạn tuần hoàn tạp sang phân số).** Viết số $1{,}3181818\ldots = 1{,}3(18)$ dưới dạng phân số tối giản.

*Lời giải.*
Tách phần không tuần hoàn $1{,}3$ ra trước:

$$1{,}3(18) = \dfrac{13}{10} + \left(\dfrac{18}{1000} + \dfrac{18}{1000 \cdot 100} + \dfrac{18}{1000 \cdot 100^2} + \ldots\right).$$

Phần trong ngoặc là tổng của cấp số nhân lùi vô hạn với $u_1 = \dfrac{18}{1000}$ và $q = \dfrac{1}{100}$:

$$S_{\text{ngoặc}} = \dfrac{18/1000}{1 - 1/100} = \dfrac{18}{1000} \cdot \dfrac{100}{99} = \dfrac{18}{990} = \dfrac{1}{55}.$$

Vậy $1{,}3(18) = \dfrac{13}{10} + \dfrac{1}{55} = \dfrac{143 + 2}{110} = \dfrac{145}{110} = \dfrac{29}{22}$.
</div>

## Ứng dụng

1. **Tổng quãng đường quả bóng nảy vô hạn lần.** Một quả bóng cao su được thả rơi từ độ cao $10\text{ m}$. Mỗi lần chạm đất, bóng nảy lên độ cao bằng $\dfrac{3}{4}$ độ cao ngay trước đó. Nếu bóng nảy mãi mãi theo lí thuyết, tổng quãng đường bóng đi được là:
   - Lần rơi đầu tiên: $10\text{ m}$.
   - Từ lần nảy thứ nhất trở đi, mỗi chu kì gồm $1$ lần đi lên và $1$ lần rơi xuống bằng nhau, tạo thành cấp số nhân lùi vô hạn với $u_1 = 2 \cdot \left(10 \cdot \dfrac{3}{4}\right) = 15\text{ m}$ và $q = \dfrac{3}{4}$.
   - Tổng quãng đường: $S = 10 + \dfrac{15}{1 - 3/4} = 10 + 60 = 70\text{ m}$.

2. **Đánh giá hiệu năng thuật toán trong Tin học.** Khi kích thước dữ liệu $n$ tăng rất lớn ($n \to +\infty$), nếu thuật toán A tốn $3n^2 + 100n$ phép tính và thuật toán B tốn $n^2 + 5000$ phép tính, thì $\lim \dfrac{3n^2 + 100n}{n^2 + 5000} = 3$. Điều này cho thấy khi $n$ lớn, thuật toán A luôn chậm gấp khoảng $3$ lần thuật toán B bất chấp hằng số $5000$ ban đầu.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa giới hạn dãy số và tổng cấp số nhân lùi vô hạn]({{ site.baseurl }}/public/images/chapter45/ex_45_01_seq_limit.svg)

1. Tính các giới hạn sau:
   a) $\lim \dfrac{5n^3 - 2n + 1}{2n^3 + n^2}$; $\qquad$ b) $\lim \dfrac{2n + 1}{n^2 + 3}$; $\qquad$ c) $\lim \dfrac{3 \cdot 2^n - 5^n}{5^n + 1}$.
2. Tính tổng của cấp số nhân lùi vô hạn: $S = 4 - \dfrac{4}{3} + \dfrac{4}{9} - \dfrac{4}{27} + \ldots$

<details markdown="1">
<summary>Đáp án</summary>

1. a) Chia tử và mẫu cho $n^3$: $\dfrac{5}{2}$.
   b) Chia tử và mẫu cho $n^2$: $\lim \dfrac{\frac{2}{n} + \frac{1}{n^2}}{1 + \frac{3}{n^2}} = \dfrac{0}{1} = 0$.
   c) Chia tử và mẫu cho $5^n$: $\lim \dfrac{3\left(\frac{2}{5}\right)^n - 1}{1 + \left(\frac{1}{5}\right)^n} = \dfrac{-1}{1} = -1$.
2. Đây là cấp số nhân lùi vô hạn với $u_1 = 4$ và $q = -\dfrac{1}{3}$ ($\lvert q \rvert < 1$):

   $$S = \dfrac{4}{1 - (-1/3)} = \dfrac{4}{4/3} = 3.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa ba kiểu hành vi của dãy số khi n tiến ra vô cực]({{ site.baseurl }}/public/images/chapter45/ex_45_01_seq_types.svg)

1. Trong các dãy số sau, dãy nào có giới hạn hữu hạn, dãy nào có giới hạn vô cực, và dãy nào **không có giới hạn** khi $n \to +\infty$?
   a) $u_n = \left(-\dfrac{2}{3}\right)^n$; $\qquad$ b) $v_n = (-1)^n$; $\qquad$ c) $w_n = \dfrac{n^2 + 1}{n + 2}$.
2. Cho hai dãy số thỏa mãn $\lim u_n = +\infty$ và $\lim v_n = 0$. Có thể kết luận ngay $\lim (u_n \cdot v_n) = 0$ không? Lấy ví dụ minh họa.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $\lim u_n = 0$ (giới hạn hữu hạn, vì $\left\lvert -\dfrac{2}{3} \right\rvert < 1$).
   b) $v_n$ dao động qua lại giữa $-1$ và $1$ mãi mãi nên **không có giới hạn**.
   c) $w_n = \dfrac{n + \frac{1}{n}}{1 + \frac{2}{n}} \to +\infty$ (giới hạn vô cực).
2. **Không!** Vì $\infty \cdot 0$ là dạng vô định. Ví dụ $u_n = n^2 \to +\infty$ và $v_n = \dfrac{1}{n} \to 0$, nhưng $u_n \cdot v_n = n \to +\infty$ (hoặc nếu $u_n = 5n, v_n = \dfrac{1}{n}$ thì $u_n v_n = 5 \to 5$).

</details>

### Bậc 3: Phân tích và Chứng minh

1. Tính giới hạn: $L = \lim \dfrac{1 + 2 + 3 + \dots + n}{n^2 + 1}$.
2. Tính giới hạn: $K = \lim \left(\sqrt{4n^2 + n} - 2n\right)$.

<details markdown="1">
<summary>Đáp án</summary>

1. Thu gọn tử thức bằng tổng cấp số cộng: $1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$.
   Khi đó:

   $$L = \lim \dfrac{n^2 + n}{2(n^2 + 1)} = \lim \dfrac{1 + \frac{1}{n}}{2\left(1 + \frac{1}{n^2}\right)} = \dfrac{1}{2}.$$

2. Nhân liên hợp $\sqrt{4n^2 + n} + 2n$:

   $$K = \lim \dfrac{(4n^2 + n) - 4n^2}{\sqrt{4n^2 + n} + 2n} = \lim \dfrac{n}{n\left(\sqrt{4 + \frac{1}{n}} + 2\right)} = \dfrac{1}{2 + 2} = \dfrac{1}{4}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Một bạn tính $\lim \left(\sqrt{n^2 + n} - n\right)$ bằng cách rút $n$ ra ngoài dấu căn: $\sqrt{n^2 + n} - n = n\sqrt{1 + \dfrac{1}{n}} - n = n\left(\sqrt{1 + \dfrac{1}{n}} - 1\right)$. Sau đó bạn cho $\dfrac{1}{n} \to 0$ nên trong ngoặc thành $\sqrt{1} - 1 = 0$, rồi kết luận giới hạn bằng $0$. Bạn ấy sai ở bước nào? Kết quả đúng là bao nhiêu?
2. Dùng công thức cấp số nhân lùi vô hạn chứng minh rằng $0{,}99999\ldots = 0{,}(9)$ bằng đúng $1$ (không nhỏ hơn $1$ chút nào!).

<details markdown="1">
<summary>Đáp án</summary>

1. Bạn ấy sai vì đã thay giới hạn $0$ vào biểu thức trong ngoặc trong khi thừa số $n$ bên ngoài đang tiến tới $+\infty$, tạo ra dạng vô định $\infty \cdot 0$ chứ không phải $0$!
   Cách đúng phải nhân liên hợp: $\lim \dfrac{n}{\sqrt{n^2 + n} + n} = \dfrac{1}{1 + 1} = \dfrac{1}{2}$.
2. $0{,}(9) = \dfrac{9}{10} + \dfrac{9}{10^2} + \dfrac{9}{10^3} + \dots$ là cấp số nhân lùi vô hạn với $u_1 = \dfrac{9}{10}, q = \dfrac{1}{10}$:

   $$S = \dfrac{9/10}{1 - 1/10} = \dfrac{9/10}{9/10} = 1.$$

</details>

### Bậc 5: Khám phá mở rộng

1. Một hình vuông cạnh $1\text{ m}$ được tô màu một góc vuông $\dfrac{1}{4}$ diện tích, phần góc còn lại lại chia làm $4$ ô vuông nhỏ và tô $1$ ô, cứ tiếp tục vô hạn lần. Tổng diện tích phần được tô màu bằng bao nhiêu phần diện tích hình vuông lớn?
2. Bông tuyết Koch được tạo bằng cách bắt đầu từ một tam giác đều diện tích $S_0$, sau mỗi bước lại gắn thêm các tam giác đều nhỏ cạnh bằng $\dfrac{1}{3}$ cạnh trước vào giữa mỗi cạnh. Hãy thử suy nghĩ xem chu vi của bông tuyết Koch tăng ra vô hạn hay hữu hạn, còn diện tích của nó lại bị chặn hay vô hạn?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính $\lim \dfrac{4n - 1}{2n + 3}$.

<details>
<summary>Đáp án</summary>

Chia tử và mẫu cho $n$: $\lim \dfrac{4 - \frac{1}{n}}{2 + \frac{3}{n}} = \dfrac{4}{2} = 2$.

</details>

**Bài tập 2 (Thông hiểu).** Tính $\lim \dfrac{2 \cdot 3^n + 5^n}{5^n - 4^n}$.

<details>
<summary>Đáp án</summary>

Chia cả tử và mẫu cho $5^n$ (cơ số lớn nhất):
$\lim \dfrac{2 \cdot \left(\frac{3}{5}\right)^n + 1}{1 - \left(\frac{4}{5}\right)^n} = \dfrac{0 + 1}{1 - 0} = 1$.

</details>

**Bài tập 3 (Vận dụng).** Viết số thập phân vô hạn tuần hoàn $0{,}272727\ldots = 0{,}(27)$ dưới dạng phân số tối giản bằng tổng cấp số nhân lùi vô hạn.

<details>
<summary>Đáp án</summary>

$0{,}(27) = \dfrac{27}{100} + \dfrac{27}{100^2} + \dfrac{27}{100^3} + \ldots$
Đây là cấp số nhân lùi vô hạn với $u_1 = \dfrac{27}{100}$ và $q = \dfrac{1}{100}$.
Tổng $S = \dfrac{27/100}{1 - 1/100} = \dfrac{27}{99} = \dfrac{3}{11}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chia cho $n^k$ bậc cao nhất (hoặc $a^n$ cơ số lớn nhất) để khử dạng vô định $\dfrac{\infty}{\infty}$; nhân liên hợp để khử dạng $\infty - \infty$.
- Ghi nhớ $\lim \dfrac{c}{n^k} = 0$ và $\lim q^n = 0$ khi $\lvert q \rvert < 1$.
- Tổng cấp số nhân lùi vô hạn ($\lvert q \rvert < 1$): $S = \dfrac{u_1}{1 - q}$.
</div>
