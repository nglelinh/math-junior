---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 437)"
slug: "12-giai-bai-ky-truoc-437"
section: "Giải bài kì trước"
author: "Tạp chí Toán học và Tuổi trẻ"
issue: 441
month: "03"
year: 2014
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/441/12-giai-bai-ky-truoc-437/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/437 (Lớp 6)

*Cho tổng $A$ gồm có $2013$ số hạng (kí hiệu $n! = 1 \cdot 2 \cdot 3 \cdots n$):*

$$A = \frac{1}{1 \cdot 1!} + \frac{1}{2 \cdot 2!} + \frac{1}{3 \cdot 3!} + \cdots + \frac{1}{n \cdot n!} + \cdots + \frac{1}{2013 \cdot 2013!}.$$

*Chứng minh rằng $A < \dfrac{3}{2}$.*

**Lời giải.** Đặt $A = 1 + \dfrac{1}{4} + \dfrac{1}{18} + B$, trong đó

$$B = \frac{1}{4 \cdot 4!} + \frac{1}{5 \cdot 5!} + \cdots + \frac{1}{2013 \cdot 2013!}.$$

Dễ thấy rằng $n \cdot n! = n \cdot 2 \cdot 3 \cdots n > 2^n$ với bất kì số nguyên $n \ge 3$, do đó

$$\frac{1}{n \cdot n!} < \frac{1}{2^n} = \frac{1}{2^{n-1}} - \frac{1}{2^n}. \tag{*}$$

Thay bất đẳng thức (*) vào biểu thức $B$ với $n$ lần lượt bằng $4, 5, \dots, 2013$ được

$$B < \frac{1}{2^3} - \frac{1}{2^4} + \frac{1}{2^4} - \frac{1}{2^5} + \cdots + \frac{1}{2^{2012}} - \frac{1}{2^{2013}} = \frac{1}{8} - \frac{1}{2^{2013}} < \frac{1}{8}.$$

Thay bất đẳng thức này vào biểu thức $A$ được

$$A = 1 + \frac{1}{4} + \frac{1}{18} + B < 1 + \frac{1}{4} + \frac{1}{18} + \frac{1}{8} = 1 + \frac{31}{72} < 1 + \frac{32}{72} = 1 + \frac{4}{9}, \text{ tức là } A < \frac{3}{2}.$$

**Nhận xét.** 1) Nếu thay bất đẳng thức (*) vào biểu thức $A$ với $n$ lần lượt bằng $3, 4, \dots, 2013$ thì vẫn thỏa mãn yêu cầu đề bài, nhưng cách giải trên cho đánh giá tốt hơn. Một số bạn thay việc sử dụng BĐT (*) bởi các BĐT sau và thay $n$ lần lượt bằng $4, 5, \dots, 2013$ cũng dẫn đến kết quả:

- Với $n \ge 2$ thì $n(n - 1) > 1$ hay $n^2 > n + 1$ nên có $\dfrac{1}{n!} - \dfrac{1}{(n+1)!} = \dfrac{n}{(n+1)!} = \dfrac{n}{(n+1) \cdot n!} > \dfrac{1}{n \cdot n!}$.
- Với $n \ge 4$ thì $\dfrac{1}{n \cdot n!} = \dfrac{1}{n \cdot 2 \cdot 3 \cdots n} < \dfrac{1}{2n \cdot 2n} < \dfrac{1}{(2n - 3)(2n - 1)} = \dfrac{1}{2}\left(\dfrac{1}{2n - 3} - \dfrac{1}{2n - 1}\right)$.

2) *Các bạn có lời giải đúng:* Học sinh đến từ Vĩnh Phúc, Nghệ An, Quảng Ngãi và TP. Hồ Chí Minh *(Việt Hải)*.

## Bài T2/437 (Lớp 7)

*Cho tam giác $ABC$ vuông tại $A$. Gọi $D$ là trung điểm của cạnh $AC$, $E$ là điểm trên cạnh $BC$ sao cho $BE = 2CE$. Chứng minh rằng $BD = 3ED$.*

**Lời giải.** Gọi $M$ là trung điểm của $BC$, $G$ là giao điểm của $AM$ và $BD$. Vì $\triangle ABC$ vuông tại $A$, $AM$ là trung tuyến nên

$$MA = MB = MC = \frac{1}{2}BC \Rightarrow \triangle MAC \text{ cân tại } M \Rightarrow \widehat{MAC} = \widehat{MCA}. \tag{1}$$

$G$ là giao điểm hai đường trung tuyến của $\triangle ABC$ nên $G$ là trọng tâm $\triangle ABC$. Ta có

$$AG = \frac{2}{3}AM = \frac{2}{3} \cdot \frac{1}{2}BC = \frac{1}{3}BC = EC. \tag{2}$$

Xét $\triangle AGD$ và $\triangle CED$, có $AD = CD$ (gt), kết hợp với (1) và (2) ta thấy $\triangle AGD = \triangle CED$ (c.g.c) $\Rightarrow GD = ED$. Vì $BD = 3GD$ nên $BD = 3ED$ (đpcm). $\square$

**Nhận xét.** Bài toán này có nhiều bạn tham gia giải và đều cho lời giải đúng. Một số bạn sử dụng tính chất đường trung bình của tam giác để chứng minh (không thuộc chương trình lớp 7). *Danh sách giải đúng:* Học sinh đến từ Phú Thọ, Vĩnh Phúc, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, Bình Định và Phú Yên *(Nguyễn Xuân Bình)*.

## Bài T3/437

*Tìm các số nguyên $x, y, z$ thỏa mãn điều kiện*

$$6(y^2 - 1) + 3(x^2 + y^2 z^2) + 2(z^2 - 9x) = 0. \tag{1}$$

**Lời giải.** Ta có

$$(1) \Leftrightarrow 3(x - 3)^2 + 6y^2 + 3y^2 z^2 + 2z^2 = 33. \tag{2}$$

Do $3(x - 3)^2 \ge 0$, $6y^2 \ge 0$, $3y^2 z^2 \ge 0$ nên $2z^2 \le 33 \Leftrightarrow z^2 \le 16$. (*)

Do $3(x - 3)^2 \vdots 3$; $6y^2 \vdots 3$; $3y^2 z^2 \vdots 3$; $33 \vdots 3$ nên $2z^2 \vdots 3 \Rightarrow z^2 \vdots 3$. (**)

Từ (*) và (**) suy ra $z^2 \in \{0; 9\}$.

- Nếu $z^2 = 0$, từ (2) ta có: $(x - 3)^2 + 2y^2 = 11$. Vì $2y^2 \le 11 \Leftrightarrow y^2 \le 5$, nên $y^2 \in \{0; 1; 4\}$.
  - Với $y^2 = 0 \Rightarrow (x - 3)^2 = 11$ (loại vì $x - 3 \notin \mathbb{Z}$).
  - Với $y^2 = 1 \Rightarrow (x - 3)^2 = 9 \Leftrightarrow \left[\begin{array}{l} x - 3 = 3 \\ x - 3 = -3 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 6 \\ x = 0. \end{array}\right.$
  - Với $y^2 = 4 \Rightarrow (x - 3)^2 = 3$ (loại vì $x - 3 \notin \mathbb{Z}$).
- Nếu $z^2 = 9$, từ (2) ta có: $(x - 3)^2 + 11y^2 = 5$. Vì $11y^2 \le 5 \Leftrightarrow y^2 \le \dfrac{5}{11}$, nên $y^2 = 0$, suy ra $(x - 3)^2 = 5$ (loại vì $x - 3 \notin \mathbb{Z}$).

Các bộ số nguyên $(x; y; z)$ bằng $(6; 1; 0)$, $(6; -1; 0)$, $(0; 1; 0)$, $(0; -1; 0)$ thỏa mãn bài toán. Vậy đó là các số nguyên cần tìm. $\square$

**Nhận xét.** Khá đông các bạn tham gia giải bài này, hầu hết các bạn đều tìm đúng kết quả. *Các bạn có lời giải ngắn gọn:* Học sinh đến từ Phú Thọ, Vĩnh Phúc, Hà Nội, Thanh Hóa và Nghệ An *(Trần Hữu Nam)*.

## Bài T4/437

*Cho $a, b, c$ là ba số thực thỏa mãn điều kiện $a \ne 0$ và $2a + 3b + 6c = 0$. Tìm khoảng cách nhỏ nhất của hai nghiệm của phương trình $ax^2 + bx + c = 0$.*

**Lời giải.** Từ $2a + 3b + 6c = 0$ suy ra $c = -\dfrac{2a + 3b}{6}$. Phương trình có

$$\Delta = b^2 - 4ac = b^2 + 4a \cdot \frac{2a + 3b}{6} = b^2 + 2ab + \frac{4}{3}a^2 = (a + b)^2 + \frac{1}{3}a^2 > 0 \quad (\text{do } a \ne 0).$$

Vì vậy phương trình luôn có hai nghiệm phân biệt $x_1, x_2$. Theo định lí Viète ta có $x_1 \cdot x_2 = \dfrac{c}{a}$ và $x_1 + x_2 = -\dfrac{b}{a}$. Do đó khoảng cách hai nghiệm của phương trình là

$$|x_1 - x_2| = \sqrt{(x_1 + x_2)^2 - 4x_1 \cdot x_2} = \sqrt{\frac{b^2 - 4ac}{a^2}} = \sqrt{\frac{b^2 + 4a \cdot \dfrac{2a + 3b}{6}}{a^2}} = \sqrt{\left(\frac{b + a}{a}\right)^2 + \frac{1}{3}}.$$

Suy ra $|x_1 - x_2| \ge \dfrac{\sqrt{3}}{3}$. Vậy khoảng cách nhỏ nhất của hai nghiệm là $\dfrac{\sqrt{3}}{3}$ khi và chỉ khi $a = -b = 6c \ne 0$, khi đó phương trình trở thành $ax^2 - ax + \dfrac{a}{6} = 0 \Leftrightarrow x^2 - x + \dfrac{1}{6} = 0$, có hai nghiệm là $\dfrac{3 \pm \sqrt{3}}{6}$. $\square$

**Nhận xét.** Các bạn tham gia giải đều tìm được kết quả đúng, tuy nhiên hầu hết các lời giải đều không trọn vẹn. *Các bạn có lời giải tốt hơn cả:* Học sinh đến từ Vĩnh Phúc, Phú Thọ, Bắc Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Nam, Quảng Ngãi, Bình Định và TP. Hồ Chí Minh *(Nguyễn Anh Quân)*.

## Bài T5/437

*Cho tam giác $ABC$ có $AB = 2$, $AC = 3$, $BC = 4$. Chứng minh rằng $\widehat{BAC} = \widehat{ABC} + 2\widehat{ACB}$.*

**Lời giải** *(theo đa số các bạn).* Trên đoạn $BC$ lấy điểm $D$ sao cho $BD = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-12-t5-437.svg' | relative_url }}" alt="Hình minh họa Bài T5/437">
  <figcaption>Hình minh họa Bài T5/437</figcaption>
</figure>

Ta có $CD = BC - BD = 3 = AC$, nên $\triangle ACD$ cân tại $C$, dẫn đến

$$\widehat{DAC} = \widehat{ADC}. \tag{1}$$

Hai tam giác $\triangle ABD$ và $\triangle CBA$ có $\widehat{ABD}$ chung, và $\dfrac{BD}{BA} = \dfrac{AB}{CB} = \dfrac{1}{2}$, suy ra $\triangle ABD \sim \triangle CBA$ (c.g.c), dẫn tới

$$\widehat{BAD} = \widehat{BCA}. \tag{2}$$

Từ (1) và (2) ta có

$$\widehat{BAC} = \widehat{BAD} + \widehat{DAC} = \widehat{ACB} + \widehat{ADC} = \widehat{ACB} + \widehat{ABC} + \widehat{BAD}.$$

Do đó $\widehat{BAC} = \widehat{ABC} + 2\widehat{ACB}$. $\square$

**Nhận xét.** Có khá đông các bạn tham gia giải bài toán này, đa số cho lời giải đúng. *Các bạn có lời giải tốt:* Học sinh đến từ Vĩnh Phúc, Phú Thọ, Hà Nội, Nghệ An và Quảng Ngãi *(Nguyễn Thanh Hồng)*.

## Bài T6/437

*Các số thực dương $a, b, c$ thỏa mãn điều kiện $a + b + c = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$. Chứng minh rằng*

$$3(a + b + c) \ge \sqrt{8a^2 + 1} + \sqrt{8b^2 + 1} + \sqrt{8c^2 + 1}.$$

**Lời giải.** Áp dụng bất đẳng thức Buniacopski cho hai dãy số $\sqrt{a}, \sqrt{b}, \sqrt{c}$ và $\dfrac{\sqrt{8a^2 + 1}}{\sqrt{a}}, \dfrac{\sqrt{8b^2 + 1}}{\sqrt{b}}, \dfrac{\sqrt{8c^2 + 1}}{\sqrt{c}}$, ta có

$$\left(\sqrt{a} \cdot \frac{\sqrt{8a^2 + 1}}{\sqrt{a}} + \sqrt{b} \cdot \frac{\sqrt{8b^2 + 1}}{\sqrt{b}} + \sqrt{c} \cdot \frac{\sqrt{8c^2 + 1}}{\sqrt{c}}\right)^2 \le (a + b + c)\left(\frac{8a^2 + 1}{a} + \frac{8b^2 + 1}{b} + \frac{8c^2 + 1}{c}\right)$$

$$\Rightarrow \left(\sqrt{8a^2 + 1} + \sqrt{8b^2 + 1} + \sqrt{8c^2 + 1}\right)^2 \le (a + b + c)\left(8(a + b + c) + \frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

Theo giả thiết $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = a + b + c$, suy ra

$$\left(\sqrt{8a^2 + 1} + \sqrt{8b^2 + 1} + \sqrt{8c^2 + 1}\right)^2 \le 9(a + b + c)^2. \tag{1}$$

Do đó $3(a + b + c) \ge \sqrt{8a^2 + 1} + \sqrt{8b^2 + 1} + \sqrt{8c^2 + 1}$. Đpcm. Dễ thấy đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

**Nhận xét.** Có thể giải bài toán bằng cách khác như sau: Áp dụng bất đẳng thức Cauchy cho hai số dương, ta có

$$\sqrt{8a^2 + 1} = \frac{a}{3}\sqrt{9\left(8 + \frac{1}{a^2}\right)} \le \frac{a}{3} \cdot \frac{9 + \left(8 + \dfrac{1}{a^2}\right)}{2} \Rightarrow \sqrt{8a^2 + 1} \le \frac{1}{6}\left(17a + \frac{1}{a}\right);$$

tương tự $\sqrt{8b^2 + 1} \le \dfrac{1}{6}\left(17b + \dfrac{1}{b}\right)$, $\sqrt{8c^2 + 1} \le \dfrac{1}{6}\left(17c + \dfrac{1}{c}\right)$. Cộng theo vế ba bất đẳng thức trên và thay $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = a + b + c$, ta được BĐT cần chứng minh. *Các bạn có bài giải tốt:* Học sinh đến từ Thái Nguyên, Bắc Ninh, Bắc Giang, Nghệ An, Quảng Trị, Gia Lai, TP. Hồ Chí Minh, Long An, Đồng Nai, Bến Tre và Sóc Trăng *(Nguyễn Anh Dũng)*.

## Bài T7/437

*Cho đường tròn tâm $O$, bán kính $R$ ngoại tiếp tam giác $ABC$ có các cạnh $AB = c$, $BC = a$, $CA = b$. Gọi $E$ là tâm đường tròn Euler của tam giác $ABC$. Chứng minh rằng nếu $a^2 + b^2 + c^2 = 5R^2$ thì $E$ nằm trên đường tròn $(O; R)$.*

**Lời giải.** Giả sử $H$ là trực tâm tam giác $ABC$ thế thì $E$ là trung điểm của đoạn $OH$. (1)

Ta có $\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}$ (kết quả quen thuộc). Từ đó

$$OH^2 = \left(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}\right)^2$$

$$\Leftrightarrow OH^2 = OA^2 + OB^2 + OC^2 + 2\overrightarrow{OA}\cdot\overrightarrow{OB} + 2\overrightarrow{OB}\cdot\overrightarrow{OC} + 2\overrightarrow{OC}\cdot\overrightarrow{OA}$$

$$\Leftrightarrow OH^2 = 3R^2 + (OA^2 + OB^2 - AB^2) + (OB^2 + OC^2 - BC^2) + (OC^2 + OA^2 - AC^2)$$

$$\Leftrightarrow OH^2 = 9R^2 - (a^2 + b^2 + c^2).$$

Từ giả thiết $a^2 + b^2 + c^2 = 5R^2$, ta thấy $OH^2 = 4R^2$, hay $OH = 2R$. (2)

Từ (1) và (2) suy ra $OE = R$, nghĩa là $E$ nằm trên đường tròn $(O; R)$ (đpcm). $\square$

**Nhận xét.** Số lời giải gửi về Tòa soạn khá nhiều, tất cả đều giải đúng. *Những bạn có lời giải gọn hơn cả:* Học sinh đến từ Hà Nội, Vĩnh Phúc, Hưng Yên, Hà Nam, Nghệ An, Hà Tĩnh, Quảng Bình, Bình Định, Long An và TP. Hồ Chí Minh *(Hồ Quang Vinh)*.

## Bài T8/437

*Giải phương trình*

$$3^x - x - 1 = \log_3 \frac{(2x + 1)\log_3(2x + 1)}{x}. \tag{1}$$

**Lời giải.** Điều kiện xác định

$$\begin{cases} 2x + 1 > 0 \\ \dfrac{(2x + 1)\log_3(2x + 1)}{x} > 0 \end{cases} \Leftrightarrow \begin{cases} x > -\dfrac{1}{2} \\ \dfrac{\log_3(2x + 1)}{x} > 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} -\dfrac{1}{2} < x < 0 \\ x > 0. \end{array}\right. \tag{*}$$

a) Với $x > 0$ thì

$$\text{PT(1)} \Leftrightarrow 3^x - x - 1 = \log_3(2x + 1) + \log_3(\log_3(2x + 1)) - \log_3 x. \tag{2}$$

Đặt $\log_3(2x + 1) = t$ ($t > 0$) thì $2x = 3^t - 1$. Khi đó PT(2) có dạng

$$3^x - x - 1 = t + \log_3 t - \log_3 x \Leftrightarrow 3^x + x + \log_3 x = 3^t + t + \log_3 t. \tag{4}$$

Xét hàm số $f(u) = 3^u + u + \log_3 u$ ($u > 0$), ta có $f'(u) = 3^u \ln 3 + 1 + \dfrac{1}{u \ln 3} > 0$ ($\forall u > 0$) nên hàm số $f(u)$ đồng biến trên $(0; +\infty)$. Do đó

$$\text{PT(4)} \Leftrightarrow f(x) = f(t) \Leftrightarrow x = t \text{ hay } 3^x - 2x - 1 = 0.$$

Xét hàm số $g(x) = 3^x - 2x - 1$ có $g'(x) = 3^x \ln 3 - 2$; $g'(x) = 0 \Leftrightarrow x = x_0 = \log_3 \dfrac{2}{\ln 3} \approx 0{,}5453$ nên hàm $g(x)$ nghịch biến trên $(-\infty; x_0)$ và đồng biến trên $(x_0; +\infty)$. Do đó phương trình $g(x) = 0$ có không quá hai nghiệm trên $\mathbb{R}$. Dễ thấy $g(0) = g(1) = 0$ nên $g(x) = 0$ có hai nghiệm $x = 0$ và $x = 1$. Đối chiếu với điều kiện $x > 0$ ta chỉ chọn được $x = 1$.

b) Xét $-\dfrac{1}{2} < x < 0$ thì

$$\text{PT(1)} \Leftrightarrow 3^x - x - 1 - \log_3(2x + 1) - \log_3(-\log_3(2x + 1)) + \log_3(-x) = 0.$$

Xét hàm số $h(x) = 3^x - x - 1 - \log_3(2x + 1) - \log_3(-\log_3(2x + 1)) + \log_3(-x)$ có

$$h'(x) = 3^x \ln 3 - 1 - \frac{2}{(2x + 1)\ln 3} - \frac{2}{(2x + 1)(\ln 3)^2 \log_3(2x + 1)} + \frac{1}{x \ln 3}.$$

Nhận thấy $h'(x) < 0$ với $-\dfrac{1}{2} < x < 0$. Do đó $h(x)$ là hàm nghịch biến trên $\left(-\dfrac{1}{2}; 0\right)$, nên $h(x) = 0$ có không quá một nghiệm trên $\left(-\dfrac{1}{2}; 0\right)$. Sử dụng máy tính cầm tay ta tìm được $x = x_1 \approx -0{,}3325$ là một nghiệm của $h(x)$ thỏa mãn $x_1 \in \left(-\dfrac{1}{2}; 0\right)$.

Vậy phương trình (1) đã cho có hai nghiệm $x = 1$ và $x = x_1$. $\square$

**Nhận xét.** a) Bài này rất nhiều bạn tham gia, tuy nhiên đa số đều cho rằng điều kiện xác định là $x > 0$ nên còn thiếu trường hợp $-\dfrac{1}{2} < x < 0$. Một số khác xét được trường hợp $-\dfrac{1}{2} < x < 0$ nhưng lại tính nhầm $(\log_3(-x))' = -\dfrac{1}{x \ln 3}$ (!); tính đúng phải là $(\log_3(-x))' = \dfrac{1}{x \ln 3}$, do đó dẫn đến kết luận thiếu mất nghiệm $x = x_1$.

b) Tuyên dương bạn *Nguyễn Như Thiệp*, 12A1, THPT Trần Quốc Toản, huyện Eakar, Đăk Lăk có lời giải tốt *(Phạm Thị Bạch Ngọc)*.

## Bài T9/437

*Tìm các số nguyên dương $n$ để phương trình sau có nghiệm nguyên dương:*

$$\frac{1}{x_1^2} + \frac{1}{x_2^2} + \cdots + \frac{1}{x_n^2} = 4. \tag{1}$$

**Lời giải.**

- Vì $x_1, x_2, \dots, x_n$ là các số nguyên dương nên $\dfrac{1}{x_1^2} + \dfrac{1}{x_2^2} + \cdots + \dfrac{1}{x_n^2} \le n$. Do đó với $n \le 3$ phương trình (1) vô nghiệm. Và với $n = 4$ phương trình trên có nghiệm nguyên dương duy nhất $x_1 = x_2 = x_3 = x_4 = 1$.
- Giả sử trong các số $x_1, x_2, \dots, x_n$ có $k$ số bằng $1$. Khi đó ta có

$$k \le \frac{1}{x_1^2} + \frac{1}{x_2^2} + \cdots + \frac{1}{x_n^2} \le k + \frac{n - k}{4}$$

(do $x_i \in \mathbb{N}^*$ nên $x_i \ge 2$ nếu $x_i \ne 1$ và có $(n - k)$ số $x_i$ như vậy).

Bởi vậy nếu $n = 5$ hoặc $n = 6$ thì $\sum_{i=1}^n \dfrac{1}{x_i^2} > 4$ khi $k \ge 4$, và $\sum_{i=1}^n \dfrac{1}{x_i^2} \le k + \dfrac{n - k}{4} = \dfrac{3k}{4} + \dfrac{n}{4} \le \dfrac{3 \cdot 3}{4} + \dfrac{6}{4} = \dfrac{15}{4} < 4$ khi $k \le 3$.

Nếu $n = 7$ thì $\sum_{i=1}^7 \dfrac{1}{x_i^2} \le \dfrac{3k}{4} + \dfrac{7}{4} \le \dfrac{3 \cdot 3}{4} + \dfrac{7}{4} = 4$ khi $k \le 3$. Đẳng thức xảy ra khi và chỉ khi trong các số $x_1, x_2, \dots, x_7$ có ba số bằng $1$, bốn số bằng $2$.

Trường hợp $n = 8$ thì $\sum_{i=1}^8 \dfrac{1}{x_i^2} > 4$ nếu $k \ge 4$, và $\sum_{i=1}^8 \dfrac{1}{x_i^2} \le \dfrac{3k}{4} + \dfrac{8}{4} \le \dfrac{3 \cdot 2}{4} + 2 < 4$ nếu $k \le 2$.

Trường hợp $n = 8, k = 3$: Không mất tính tổng quát ta giả sử $x_6 = x_7 = x_8 = 1$, $x_1 \ge x_2 \ge x_3 \ge x_4 \ge x_5 \ge 2$. Phương trình (1) tương đương với

$$\frac{1}{x_1^2} + \frac{1}{x_2^2} + \cdots + \frac{1}{x_5^2} = 1.$$

Giả sử trong các số $x_1, x_2, x_3, x_4, x_5$ có $l$ số bằng $2$. Ta có $\sum_{i=1}^5 \dfrac{1}{x_i^2} > 4 \cdot \dfrac{1}{4} = 1$ nếu $l \ge 4$, và $\sum_{i=1}^5 \dfrac{1}{x_i^2} \le \dfrac{l}{4} + \dfrac{5 - l}{9} = \dfrac{5l}{36} + \dfrac{5}{9} \le \dfrac{5 \cdot 3}{36} + \dfrac{5}{9} = \dfrac{35}{36} < 1$ nếu $l \le 3$. Vậy với $n = 8$ phương trình (1) vô nghiệm.

- $n = 9$: phương trình (1) có nghiệm $(x_1, x_2, \dots, x_9) = (6, 3, 3, 2, 2, 2, 1, 1, 1)$.
- $n = 10$: phương trình (1) có nghiệm $(x_1, x_2, \dots, x_{10}) = (4, 4, 4, 4, 2, 2, 2, 1, 1, 1)$.
- $n = 11$: phương trình (1) có nghiệm $(x_1, x_2, \dots, x_{11}) = (12, 12, 4, 4, 3, 2, 2, 2, 1, 1, 1)$.

*Nhận xét:*

$$\frac{1}{x_1^2} + \frac{1}{x_2^2} + \cdots + \frac{1}{x_n^2} = \frac{1}{x_1^2} + \frac{1}{x_2^2} + \cdots + \frac{1}{x_{n-1}^2} + \frac{1}{(2x_n)^2} + \frac{1}{(2x_n)^2} + \frac{1}{(2x_n)^2} + \frac{1}{(2x_n)^2}.$$

Do đó nếu với $n$ phương trình (1) có nghiệm thì điều đó cũng đúng nếu ta thay $n$ bởi $n + 3$.

Như vậy phương trình (1) có nghiệm nguyên dương khi và chỉ khi $n \notin \{1, 2, 3, 5, 6, 8\}$. $\square$

**Nhận xét.** Có hai bạn có lời giải đúng: *Nguyễn Viết Hoàng* (10T1, THPT chuyên ĐHSP Hà Nội) và *Nguyễn Trung Hiếu* (12T1, THPT chuyên Hưng Yên) *(Nguyễn Minh Đức)*.

## Bài T10/437

*Chứng minh rằng với mọi tam giác $ABC$, ta luôn có*

$$\frac{\cos\left(\dfrac{B}{2} - \dfrac{C}{2}\right)}{\sin\dfrac{A}{2}} + \frac{\cos\left(\dfrac{C}{2} - \dfrac{A}{2}\right)}{\sin\dfrac{B}{2}} + \frac{\cos\left(\dfrac{A}{2} - \dfrac{B}{2}\right)}{\sin\dfrac{C}{2}} \le 2\left(\frac{\tan\dfrac{A}{2}}{\tan\dfrac{B}{2}} + \frac{\tan\dfrac{B}{2}}{\tan\dfrac{C}{2}} + \frac{\tan\dfrac{C}{2}}{\tan\dfrac{A}{2}}\right). \tag{1}$$

**Lời giải** *(Theo đa số các bạn).* Sử dụng công thức phụ chéo, ta viết (1) dưới dạng

$$\frac{\cos\left(\dfrac{B}{2} - \dfrac{C}{2}\right)}{\cos\left(\dfrac{B}{2} + \dfrac{C}{2}\right)} + \frac{\cos\left(\dfrac{C}{2} - \dfrac{A}{2}\right)}{\cos\left(\dfrac{C}{2} + \dfrac{A}{2}\right)} + \frac{\cos\left(\dfrac{A}{2} - \dfrac{B}{2}\right)}{\cos\left(\dfrac{A}{2} + \dfrac{B}{2}\right)} \le 2\left(\frac{\tan\dfrac{A}{2}}{\tan\dfrac{B}{2}} + \frac{\tan\dfrac{B}{2}}{\tan\dfrac{C}{2}} + \frac{\tan\dfrac{C}{2}}{\tan\dfrac{A}{2}}\right)$$

$$\Leftrightarrow \frac{1 + \tan\dfrac{A}{2}\tan\dfrac{B}{2}}{1 - \tan\dfrac{A}{2}\tan\dfrac{B}{2}} + \frac{1 + \tan\dfrac{B}{2}\tan\dfrac{C}{2}}{1 - \tan\dfrac{B}{2}\tan\dfrac{C}{2}} + \frac{1 + \tan\dfrac{C}{2}\tan\dfrac{A}{2}}{1 - \tan\dfrac{C}{2}\tan\dfrac{A}{2}} \le 2\left(\frac{\tan\dfrac{A}{2}\tan\dfrac{C}{2}}{\tan\dfrac{B}{2}\tan\dfrac{C}{2}} + \frac{\tan\dfrac{B}{2}\tan\dfrac{A}{2}}{\tan\dfrac{C}{2}\tan\dfrac{A}{2}} + \frac{\tan\dfrac{C}{2}\tan\dfrac{B}{2}}{\tan\dfrac{A}{2}\tan\dfrac{B}{2}}\right). \tag{2}$$

Để ý thấy $\tan\dfrac{A + B}{2} = \cot\dfrac{C}{2} \Leftrightarrow \tan\dfrac{A}{2}\tan\dfrac{B}{2} + \tan\dfrac{B}{2}\tan\dfrac{C}{2} + \tan\dfrac{C}{2}\tan\dfrac{A}{2} = 1$.

Đặt $\tan\dfrac{A}{2}\tan\dfrac{B}{2} = x$, $\tan\dfrac{B}{2}\tan\dfrac{C}{2} = y$, $\tan\dfrac{C}{2}\tan\dfrac{A}{2} = z$, thì $x, y, z$ là các số dương thỏa mãn điều kiện $x + y + z = 1$ (3) và (2) có dạng

$$\frac{1 + x}{1 - x} + \frac{1 + y}{1 - y} + \frac{1 + z}{1 - z} \le 2\left(\frac{x}{z} + \frac{z}{y} + \frac{y}{x}\right) \tag{4}$$

$$\Leftrightarrow \frac{2x}{y + z} + \frac{2y}{z + x} + \frac{2z}{x + y} + 3 \le 2\left(\frac{x}{z} + \frac{z}{y} + \frac{y}{x}\right)$$

$$\Leftrightarrow \frac{xy}{z(y + z)} + \frac{yz}{x(z + x)} + \frac{xz}{y(x + y)} \ge \frac{3}{2} \Leftrightarrow \frac{x^2 y^2}{xyz(y + z)} + \frac{y^2 z^2}{xyz(z + x)} + \frac{x^2 z^2}{xyz(x + y)} \ge \frac{3}{2}. \tag{5}$$

Nhận xét rằng, theo BĐT Cauchy, Bunyakovsky thì $(xy + yz + zx)^2 \ge 3xyz(x + y + z)$ và

$$\left(\frac{x^2 y^2}{xyz(y + z)} + \frac{y^2 z^2}{xyz(z + x)} + \frac{x^2 z^2}{xyz(x + y)}\right)\left(xyz(y + z) + xyz(z + x) + xyz(x + y)\right) \ge (xy + yz + zx)^2$$

nên (4) được chứng minh. Đẳng thức xảy ra khi $x = y = z$ tức là tam giác $ABC$ đều. $\square$

**Nhận xét.** *Các bạn có lời giải đúng:* Học sinh đến từ Hòa Bình, Hưng Yên, Hà Nội, Hà Tĩnh, Nam Định, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Trị, Quảng Nam, Bình Định, Phú Yên, Đăk Lăk, Gia Lai, Hà Nam, TP. Hồ Chí Minh, Long An, Đồng Nai, Vĩnh Long và Đồng Tháp *(Nguyễn Văn Mậu)*.

## Bài T11/437

*Cho dãy số $(a_n)$ được xác định bởi $a_1 = 34$ và $a_{n+1} = 4a_n^3 - 104a_n^2 - 107a_n$ với mọi số nguyên dương $n$. Tìm tất cả các số nguyên tố $p$ thỏa mãn hai điều kiện $p \equiv 3 \pmod 4$ và $a_{2013} + 1$ chia hết cho $p$.*

**Lời giải** *(Theo bạn Nguyễn Trung Hiếu, 12 Toán 1, THPT chuyên Hưng Yên).*

**Bổ đề.** *Cho $p$ là số nguyên tố $p \equiv 3 \pmod 4$. Nếu $a, b \in \mathbb{N}^*$ mà $a^2 + b^2 \vdots p$ thì $a \vdots p$ và $b \vdots p$.*

*Chứng minh.* Giả sử $a \not\vdots p$. Khi đó $b \not\vdots p$. Ta có $p = 4k + 3$. Theo định lí Fermat nhỏ

$$a^{p-1} \equiv b^{p-1} \equiv 1 \pmod p \Leftrightarrow a^{4k+2} \equiv b^{4k+2} \equiv 1 \pmod p.$$

Từ điều kiện $a^2 + b^2 \equiv 0 \pmod p \Rightarrow a^2 \equiv -b^2 \pmod p \Rightarrow a^{4k+2} \equiv -b^{4k+2} \pmod p$. Từ đó $1 \equiv -1 \pmod p \Rightarrow p = 2$. Mâu thuẫn. Bổ đề được chứng minh.

Trở lại bài toán: Ta có

$$a_{n+1} - 27 = 4a_n^3 - 104a_n^2 - 107a_n - 27 = (a_n - 27)(2a_n + 1)^2,$$

tức là $\dfrac{a_{n+1} - 27}{a_n - 27} = (2a_n + 1)^2$. Do đó

$$\prod_{k=1}^n \frac{a_{k+1} - 27}{a_k - 27} = \prod_{k=1}^n (2a_k + 1)^2 = A^2, \quad \text{ở đó } A = \prod_{k=1}^n (2a_k + 1).$$

Vế trái là $\dfrac{a_{n+1} - 27}{a_1 - 27} = \dfrac{a_{n+1} - 27}{7}$. Suy ra $a_{n+1} - 27 = 7A^2 \Rightarrow a_{n+1} + 1 = 7(4 + A^2)$.

Giả sử $p \equiv 3 \pmod 4$, $p \mid (a_{2013} + 1)$. Nếu $p > 7$ thì $p \mid (4 + A^2) \Rightarrow p \mid (2^2 + A^2)$. Theo bổ đề ta có $p \mid 2$. Vô lí. Vậy $p = 7$. Đó là số nguyên tố duy nhất thỏa mãn điều kiện đề bài. $\square$

**Nhận xét.** Nhiều bạn coi bổ đề nói trên là quen thuộc nên không chứng minh. *Các bạn có lời giải tốt:* Mai Tiến Luật (Bình Định), Trịnh Ngọc Tú (Hà Nam), Đỗ Nguyễn Vĩnh Huy (TP. Hồ Chí Minh), Phạm Việt Anh (Nghệ An), Quản Đức Bình (Phú Thọ) *(Đặng Hùng Thắng)*.

## Bài T12/437

*Cho năm điểm $A, B, C, D, E$ cùng nằm trên một đường tròn $(O)$. Gọi $M$ là trung điểm của $DE$. Các đường tròn Euler của các tam giác $ADE$ và $BDE$ cắt nhau tại $C'$ (khác $M$); các đường tròn Euler của các tam giác $BDE$ và $CDE$ cắt nhau tại $A'$ (khác $M$); các đường tròn Euler của các tam giác $CDE$ và $ADE$ cắt nhau tại $B'$ (khác $M$). Chứng minh rằng các đường thẳng $AA', BB'$ và $CC'$ đồng quy.*

**Lời giải.** Gọi $G_a, G_b, G_c$ theo thứ tự là trọng tâm của các tam giác $ADE, BDE, CDE$; $E_a, E_b, E_c$ theo thứ tự là tâm đường tròn Euler của các tam giác $ADE, BDE, CDE$; $G_e$ là trọng tâm của tam giác $E_a E_b E_c$; $F_a, F_b, F_c$ theo thứ tự là trung điểm của $E_b E_c, E_c E_a, E_a E_b$ (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-12-t12-437.svg' | relative_url }}" alt="Hình minh họa Bài T12/437">
  <figcaption>Hình minh họa Bài T12/437</figcaption>
</figure>

Ta thấy phép vị tự $V_M^{\frac{1}{3}}$ theo thứ tự biến $A, B, C$ thành $G_a, G_b, G_c$; phép vị tự $V_O^{\frac{3}{2}}$ theo thứ tự biến $G_a, G_b, G_c$ thành $E_a, E_b, E_c$; phép vị tự $V_{G_e}^{-\frac{1}{2}}$ thứ tự biến $E_a, E_b, E_c$ thành $F_a, F_b, F_c$; $V_M^2$ theo thứ tự biến $F_a, F_b, F_c$ thành $A', B', C'$.

Từ đó, chú ý rằng $\dfrac{1}{3} \cdot \dfrac{3}{2} \cdot \left(-\dfrac{1}{2}\right) \cdot 2 = -\dfrac{1}{2} \ne 1$, suy ra tồn tại điểm $S$ sao cho phép vị tự $V_S^{-\frac{1}{2}}$ theo thứ tự biến $A, B, C$ thành $A', B', C'$. Điều đó có nghĩa là $AA', BB', CC'$ đồng quy (tại $S$). $\square$

**Nhận xét.** 1) Bài toán này không khó, khá nhiều bạn tham gia giải. 2) Vì không nhận thấy bản chất vị tự của bài toán nên có nhiều lời giải dài và không sáng sủa. 3) *Các bạn có lời giải tương đối tốt:* Học sinh đến từ Hòa Bình, Hưng Yên, Hà Nội, Hà Nam, Nam Định, Nghệ An, Bình Định, Quảng Bình và Bến Tre *(Nguyễn Minh Hà)*.

## Bài L1/437

*Cho cơ hệ như hình vẽ: Hai vật nhỏ có khối lượng $m_1 = m_2 = m$ nối với nhau bằng đoạn dây nhẹ không co dãn; lò xo nhẹ có độ cứng $k$. Người ta đưa vật $m_2$ theo phương thẳng đứng để dây nối giữa hai vật bị kéo căng và lò xo dãn một đoạn $\Delta l = 6\Delta l_0$ (với $\Delta l_0 = \dfrac{mg}{k}$) rồi thả nhẹ. Tìm độ nén cực đại của lò xo trong quá trình các vật chuyển động.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-12-l1-437.svg' | relative_url }}" alt="Hình minh họa Bài L1/437">
  <figcaption>Hình minh họa Bài L1/437</figcaption>
</figure>

**Lời giải.** Ở vị trí cân bằng lò xo giãn một đoạn $\Delta l_c = \dfrac{2mg}{k} = 2\Delta l_0$.

Sau khi thả, ban đầu hai vật dao động điều hòa với tần số góc $\omega = \sqrt{\dfrac{k}{2m}}$ và biên độ $A = 4\Delta l_0$. Lúc $m_2$ đi lên, vượt qua vị trí cân bằng và cách vị trí cân bằng một đoạn $\Delta l_1 = 2\Delta l_0$ (khi đó lò xo không biến dạng) thì lực căng dây bằng $0$, sau đó dây bị chùng, vật $m_2$ chuyển động chậm dần đều đi lên còn $m_1$ dao động điều hòa với tần số góc $\omega' = \sqrt{\dfrac{k}{m}}$ và vận tốc ban đầu của quá trình mới là $v_1 = \omega\sqrt{A^2 - \Delta l_1^2} = g\sqrt{6\Delta l_0}$. Biên độ dao động mới của $m_1$ là

$$A' = \sqrt{\Delta l_0^2 + \frac{v_1^2}{\omega'^2}} = \sqrt{\Delta l_0^2 + \frac{6g^2 \Delta l_0 m^2}{k^2}} = \sqrt{7}\Delta l_0.$$

Vậy độ nén cực đại của lò xo là

$$\Delta l_{\max} = A' - \Delta l_0 = \Delta l_0(\sqrt{7} - 1). \ \square$$

**Nhận xét.** *Các bạn có lời giải đúng:* Vĩnh Phúc (Nguyễn Mạnh Dũng, Nguyễn Mạnh Dân, Vũ Đức Thắng – 10A3 THPT chuyên); Nghệ An (Phan Quốc Vương – 11A1 THPT Diễn Châu 3).

## Bài L2/437

*Một khối lập phương cạnh $a$ có dòng điện cường độ $I$ chạy qua sáu cạnh của nó như hình vẽ. Tìm cảm ứng từ tại tâm của khối lập phương.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-12-l2-437-a.svg' | relative_url }}" alt="Hình đề bài L2/437 — Dòng điện chạy qua 6 cạnh khối lập phương">
  <figcaption>Hình đề bài L2/437</figcaption>
</figure>

**Lời giải.** Xét dòng điện chạy qua dây dẫn $BA$ gây ra cảm ứng từ tại tâm $O$. Từ hình vẽ ta tính được khoảng cách từ dây dẫn $BA$ đến tâm $O$ là

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/441/figures/fig-12-l2-437-b.svg' | relative_url }}" alt="Hình lời giải L2/437 — Khoảng cách từ dây dẫn BA đến tâm O">
  <figcaption>Hình lời giải L2/437</figcaption>
</figure>

$$OM = \sqrt{MK^2 + KO^2} = \sqrt{\frac{a^2}{4} + \frac{a^2}{4}} = \frac{a\sqrt{2}}{2}.$$

$$\cos\alpha_1 = \frac{MA}{OA} = \frac{MA}{\sqrt{OM^2 + MA^2}} = \frac{1}{\sqrt{3}}.$$

Cảm ứng từ do dây dẫn $AB$ gây ra tại $O$ là

$$B_O = \frac{\mu_0 I}{4\pi \cdot OM}(\cos\alpha_1 + \cos\alpha_2) \quad (\alpha_1 = \alpha_2 = \alpha) = \frac{\mu_0 I}{2\pi \cdot \sqrt{2}a} \cdot 2\cos\alpha = \frac{\mu_0 I}{\sqrt{6}\pi a}.$$

Chiếu vectơ cảm ứng từ $\vec{B}_O$ lên các trục tọa độ, ta có

$$B_{Ox} = 0; \qquad B_{Oy} = B_O \cos 45^\circ = \frac{\mu_0 I}{\sqrt{3}\pi a}; \qquad B_{Oz} = B_O \sin 45^\circ = \frac{\mu_0 I}{\sqrt{3}\pi a}.$$

Tương tự với các dòng điện còn lại, ta thu được độ lớn vectơ cảm ứng từ tổng hợp theo các trục tọa độ $B_x = B_y = B_z = \dfrac{2\mu_0 I}{\sqrt{3}\pi a}$. Cảm ứng từ tổng hợp do các dòng điện sinh ra tại $O$ là

$$B = \sqrt{B_x^2 + B_y^2 + B_z^2} = \frac{2\mu_0 I}{\pi a}. \ \square$$

**Nhận xét.** Các bạn gửi bài đều có lời giải đúng, trong đó lời giải của bạn *Lê Xuân Bảo* (12A3, THPT chuyên Phan Bội Châu, Nghệ An) ngắn gọn, chính xác *(Đặng Thanh Hải)*.
