---
layout: thtt_article
title: "Giải các bài toán số 150 (Bài 1/150 – Bài 12/150)"
slug: "02-giai-bai-ky-truoc-150"
section: "Giải bài kỳ trước"
issue: 153
month: "1–2"
year: 1987
magazine_pages: "3–8"
lang: vi
permalink: /thtt/153/02-giai-bai-ky-truoc-150/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải bài kỳ trước">
  <figcaption>Tiêu đề chuyên mục Giải bài kỳ trước (THTT Số 153, tr. 3)</figcaption>
</figure>

## Bài 1/150

**Đề bài.** Dãy số thực $\{a_n\}_{n=1}^{\infty}$ xác định như sau:

$$a_1 = 1, \qquad a_{n+1} = 1 + a_1a_2\dots a_n, \quad \forall n \ge 1.$$

Đặt $S_n = \sum_{k=1}^{n} \frac{1}{a_k}$. Tính $\lim_{n \to \infty} S_n$.

*Lời giải (của Lê Minh Chuẩn, 11 CT Quảng Nam – Đà Nẵng).*

Theo giả thiết $a_{i+1} = 1 + a_1a_2\dots a_i,\; \forall i \ge 1$, nên với mọi $i > 1$:

$$\frac{1}{a_{i+1} - 1} = \frac{1}{a_1a_2\dots a_i} = \frac{1}{a_1a_2\dots a_{i-1}} \cdot \frac{1}{a_i} = \frac{1}{a_i - 1} \cdot \frac{1}{a_i} = \frac{1}{a_i - 1} - \frac{1}{a_i},$$

hay

$$\frac{1}{a_i} = \frac{1}{a_i - 1} - \frac{1}{a_{i+1} - 1}, \qquad \forall i > 1.$$

Vậy

$$S_n = \sum_{i=1}^{n} \frac{1}{a_i} = \frac{1}{a_1} + \sum_{i=2}^{n} \frac{1}{a_i} = \frac{1}{a_1} + \frac{1}{a_2 - 1} - \frac{1}{a_{n+1} - 1} = 2 - \frac{1}{a_{n+1} - 1}.$$

Mà $\lim_{n \to \infty}(a_{n+1} - 1) = \lim_{n \to \infty}(a_1\dots a_n) = \infty$ nên $\lim_{n \to \infty} \frac{1}{a_{n+1} - 1} = 0$.

Vậy $\lim_{n \to \infty} S_n = 2$.

*Nhận xét:* Các bạn gửi bài đến đều có lời giải đúng. — *Đ.B.K.*

## Bài 2/150

**Đề bài.** Dãy số nguyên dương $\{a_n\}_{n=0}^{\infty}$ thỏa mãn điều kiện sau:

$$a_0 < a_1 \le a_0 + 20, \quad a_1 < a_2 \le a_1 + 20, \quad a_2 < a_3 \le a_2 + 20, \dots$$

Chứng minh rằng số thập phân $b = 0,a_0a_1a_2\dots$ trong đó các chữ số của $a_0, a_1, a_2, \dots$ được viết liên tiếp theo thứ tự đó, là không tuần hoàn.

*Lời giải.* Giả sử $b$ là số thập phân tuần hoàn chu kỳ $p$.

Chọn số nguyên dương $t > 2p + 2$ và $t$ đủ lớn để $10^t > a_0$. Khi đó sẽ có $n$ sao cho:

$$a_n < 10^t \le a_{n+1}.$$

Mà theo giả thiết $a_{n+1} \le a_n + 20 < 10^t + 20$, suy ra:

$$1\underbrace{00\dots 0}_{t\text{ chữ số }0} \le a_{n+1} < 1\underbrace{0\dots 0}_{t-2\text{ chữ số }0}20.$$

Suy ra $a_{n+1}$ là một số chứa ít nhất $t - 2$ chữ số $0$ liên tiếp nhau mà $t - 2 > 2p$ nên chu kỳ gồm $p$ chữ số $0$: vô lý vì $a_n \to \infty$ khi $n \to \infty$ (do $a_0 < a_1 < a_2 < \dots$).

Vậy $b$ là số thập phân không tuần hoàn.

*Nhận xét:*
- Các bạn giải bài này đều đi đúng hướng nhưng đều lập luận thiếu chính xác.
- Bạn Lê Đình Thông (11C1 Quốc học Huế) có nhận xét đúng là có thể thay số $20$ bởi một số thực bất kỳ lớn hơn $1$. — *Đ.B.K.*

## Bài 3/150

**Đề bài.** Giả thiết $0 < a_1 \le a_2 \le \dots \le a_n$ và $a_n \cdot a_{\lfloor (n+1)/2 \rfloor} \le 1$. Chứng minh rằng:

$$\frac{n}{1 + \sqrt[n]{\prod_{i=1}^{n} a_i}} \ge \sum_{i=1}^{n} \frac{1}{1 + a_i}.$$

*Lời giải (của một bạn không ghi tên).*

Với $a_1, a_2 > 0$ và $a_1 a_2 \le 1$, ta thấy:

$$\begin{aligned}
\frac{2}{1 + \sqrt{a_1a_2}} - \left(\frac{1}{1+a_1} + \frac{1}{1+a_2}\right)
&= \left(\frac{1}{1+\sqrt{a_1a_2}} - \frac{1}{1+a_1}\right) + \left(\frac{1}{1+\sqrt{a_1a_2}} - \frac{1}{1+a_2}\right) \\
&= \frac{\sqrt{a_1}(\sqrt{a_1} - \sqrt{a_2})}{(1+\sqrt{a_1a_2})(1+a_1)} + \frac{\sqrt{a_2}(\sqrt{a_2} - \sqrt{a_1})}{(1+\sqrt{a_1a_2})(1+a_2)} \\
&= \frac{(\sqrt{a_1} - \sqrt{a_2})^2(1 - \sqrt{a_1a_2})}{(1+\sqrt{a_1a_2})(1+a_1)(1+a_2)} \ge 0.
\end{aligned}$$

Vậy có:

$$\frac{2}{1 + \sqrt{a_1a_2}} \ge \frac{1}{1+a_1} + \frac{1}{1+a_2}. \tag{1}$$

Dấu bằng xảy ra khi $a_1 = a_2$ hoặc $a_1 a_2 = 1$.

Áp dụng (1) vào bài ta có:

$$\sum_{i=1}^{n} \frac{1}{1+a_i} \le \sum_{i=1}^{\lfloor (n+1)/2 \rfloor} \frac{2}{1 + \sqrt{a_i a_{n+1-i}}}$$

(với $n$ lẻ thì số hạng giữa chỉ tính một lần). Dấu bằng xảy ra khi $a_1 = a_2 = \dots = a_n$ hoặc $n$ chẵn và $a_i a_{n+1-i} = 1$.

Xét hàm số $f(x) = \frac{1}{1 + e^x}$ ta thấy $f(x)$ là hàm số lõm với $x \le 0$ bởi vì:

$$f'(x) = -\frac{e^x}{(1+e^x)^2} \qquad \text{và} \qquad f''(x) = \frac{e^x(e^x - 1)}{(1+e^x)^3} \le 0 \quad (\text{với } x \le 0).$$

Áp dụng bất đẳng thức Jensen vào hàm lõm với các $x_i \le 0$ và $e^{x_i} = \sqrt{a_i a_{n+1-i}} \le 1$, ta có:

$$\sum_{i=1}^{n} \frac{1}{1 + a_i} \le \sum_{i=1}^{n} \frac{1}{1 + \sqrt{a_i a_{n+1-i}}} \le \frac{n}{1 + \sqrt[n]{\prod_{i=1}^{n} a_i}}.$$

Đẳng thức xảy ra khi $a_1 = a_2 = \dots = a_n$, hoặc $n$ chẵn và $a_i a_{n+1-i} = 1$ ($i = 1, 2, \dots, n$) (đpcm).

*Nhận xét:* Các bạn Nguyễn Lê Dũng (9CT trường PTCS Trần Quốc Toản, Nha Trang); Bùi Thanh An (Phan Bội Châu, Nghệ Tĩnh), Nguyễn Thị Thu Thủy (lớp 12A Trưng Vương, Nghĩa Bình), Phan Long An (11T PTTH Lê Quý Đôn, Nha Trang), Hoàng Dương Lân (10A Ba Đình Hà Nội), Lê Đình Thông (11 chuyên toán, Quốc học Huế), Mai Tuấn Phước (11CT Quảng Nam – Đà Nẵng) có lời giải có ý tốt nhưng rất tiếc là đều có thiếu sót về kỹ năng. Trường hợp đẳng thức xảy ra dấu bằng đều thiếu trường hợp $a_i a_{n+1-i} = 1$ và $n$ chẵn. — *V.Đ.H.*

## Bài 4/150

**Đề bài.** Giải phương trình:

$$\left(\sqrt{\sqrt{x^2 - 8x + 7} + \sqrt{x^2 - 8x - 9}}\right)^x + \left(\sqrt{\sqrt{x^2 - 8x + 7} - \sqrt{x^2 - 8x - 9}}\right)^x = 2^{x+1}.$$

*Lời giải.*

**Cách 1** *(bạn Trần Xuân Nhân, lớp 11 trường PTTH Nguyễn Văn Trỗi, Nha Trang).* Điều kiện để phương trình có nghiệm:

$$x^2 - 8x - 9 \ge 0 \implies x \le -1 \quad \text{hoặc} \quad x \ge 9. \tag{1}$$

Vì $\sqrt{x^2 - 8x + 7} - \sqrt{x^2 - 8x - 9} = \frac{16}{\sqrt{x^2 - 8x + 7} + \sqrt{x^2 - 8x - 9}}$, đặt $u = \sqrt{x^2 - 8x + 7} + \sqrt{x^2 - 8x - 9} > 0$ thì phương trình đã cho là:

$$(\sqrt{u})^x + \left(\frac{4}{\sqrt{u}}\right)^x = 2^{x+1} \iff \left(\frac{\sqrt{u}}{2}\right)^x + \left(\frac{2}{\sqrt{u}}\right)^x = 2.$$

Lại đặt $t = \left(\frac{\sqrt{u}}{2}\right)^x > 0$ ta có: $t + \frac{1}{t} = 2 \implies t = 1$.

Suy ra $\left(\frac{\sqrt{u}}{2}\right)^x = 1$. Do điều kiện (1) ($x \ne 0$) nên ta có $\frac{\sqrt{u}}{2} = 1$ hay là $u = 4$, tức là $\sqrt{x^2 - 8x + 7} + \sqrt{x^2 - 8x - 9} = 4$, do đó ta cũng có $\sqrt{x^2 - 8x + 7} - \sqrt{x^2 - 8x - 9} = 4$, suy ra $\sqrt{x^2 - 8x - 9} = 0$, hay là $x = -1$ hoặc $x = 9$.

Thử lại ta thấy hai giá trị này là nghiệm của phương trình đã cho.

**Cách 2** *(của một số bạn).* Điều kiện để phương trình có nghĩa là $x \le -1$ hoặc $x \ge 9$. Áp dụng bất đẳng thức Côsi ta có:

$$\begin{aligned}
&\left(\sqrt{\sqrt{x^2 - 8x + 7} - \sqrt{x^2 - 8x - 9}}\right)^x + \left(\sqrt{\sqrt{x^2 - 8x + 7} + \sqrt{x^2 - 8x - 9}}\right)^x \\
&\ge 2\sqrt{\left[(\sqrt{x^2 - 8x + 7})^2 - (\sqrt{x^2 - 8x - 9})^2\right]^x} = 2\sqrt{16^x} = 2 \cdot 2^{2x} \text{ (với } x\text{)} \dots
\end{aligned}$$

Chú ý: mỗi căn bên ngoài có lũy thừa $x$, nên tích hai số hạng là $\left(\sqrt{16}\right)^x = 4^x$, căn bậc hai của tích là $2^x$, do đó vế trái $\ge 2 \cdot 2^x = 2^{x+1}$.

Đẳng thức xảy ra khi

$$\left(\sqrt{\sqrt{x^2 - 8x + 7} - \sqrt{x^2 - 8x - 9}}\right)^x = \left(\sqrt{\sqrt{x^2 - 8x + 7} + \sqrt{x^2 - 8x - 9}}\right)^x,$$

tức là khi $x^2 - 8x - 9 = 0$ hoặc khi $x = 0$. Do điều kiện $x \le -1$ hoặc $x \ge 9$ ta có $x^2 - 8x - 9 = 0$ và có $x = -1$ hoặc $x = 9$. Phép thử cho ta kết luận đây là $2$ nghiệm của phương trình.

*Nhận xét:* Phần lớn các bạn giải bài toán này đều quên loại nghiệm $x = 0$ theo điều kiện để cho phương trình có nghĩa. — *V.Đ.H.*

## Bài 5/150

**Đề bài.** Giải và biện luận phương trình:

$$18x^3 + 63x^2 + 73x + 28 = \frac{a}{6x + 7}.$$

*Lời giải.* Điều kiện $x \ne -\frac{7}{6}$.

Ta có $18x^3 + 63x^2 + 73x + 28 = \frac{1}{12}(6x + 7)\left[(6x + 7)^2 - 1\right]$, nên phương trình tương đương với:

$$(6x + 7)^2\left[(6x + 7)^2 - 1\right] = 12a. \tag{1}$$

Đặt $y = (6x + 7)^2,\; y > 0$, phương trình trở thành:

$$y^2 - y - 12a = 0, \tag{2}$$

có $\Delta = 1 + 48a$. Vậy:

1. Nếu $a < -\frac{1}{48}$ thì (2) vô nghiệm nên (1) cũng vô nghiệm.
2. Nếu $a = -\frac{1}{48}$ thì (2) có nghiệm kép $y = \frac{1}{2}$, từ đó (1) có hai nghiệm: $x_{1,2} = \frac{1}{6}\left(-7 \pm \frac{\sqrt{2}}{2}\right)$.
3. Nếu $-\frac{1}{48} < a < 0$ thì $\Delta > 0$ và phương trình (2) có $2$ nghiệm phân biệt dương:
   $$y_1 = \frac{1 + \sqrt{\Delta}}{2}, \qquad y_2 = \frac{1 - \sqrt{\Delta}}{2},$$
   nên phương trình (1) có $4$ nghiệm phân biệt:
   $$x_{1,2,3,4} = \frac{1}{6}\left(-7 \pm \sqrt{\frac{1 \pm \sqrt{48a + 1}}{2}}\right).$$
4. Nếu $a = 0$ thì (2) có nghiệm $y_1 = 1,\; y_2 = 0$ (loại). Vậy phương trình (1) có $2$ nghiệm: $x_1 = -\frac{4}{3},\; x_2 = -1$.
5. Nếu $a > 0$ thì (2) có $2$ nghiệm trái dấu $\frac{1 - \sqrt{\Delta}}{2} < 0 < \frac{1 + \sqrt{\Delta}}{2}$ nên phương trình (1) có $2$ nghiệm phân biệt:
   $$x_{1,2} = \frac{1}{6}\left(-7 \pm \sqrt{\frac{1 + \sqrt{48a + 1}}{2}}\right).$$

*Nhận xét:* Các bạn Phạm Ngọc Quang, Trần Việt Dũng (11CT Hà Nội – Amsterdam), Trần Xuân Nhân (11B10 PTTH Nguyễn Văn Trỗi, Nha Trang), Lê Đình Thông (11CT Quốc học Huế), Đoàn Quốc Chiến (11A0, ĐHTH Hà Nội) có lời giải tốt. — *T.V.T.*

## Bài 6/150

**Đề bài.** $A, B, C$ là ba góc của $\triangle ABC$ (đo bằng radian). Tìm giá trị nhỏ nhất của biểu thức:

$$M = \frac{A + B}{AB^2C^3}$$

khi $\triangle ABC$ thay đổi.

*Lời giải (Đỗ Ngọc Minh Châu, Mai Phước Tuấn, Lê Minh Chuẩn, Đinh Văn Hùng, Mai Văn Huỳnh, Nguyễn Thị Thu Thủy, Lê Đình Thông, Trần Quốc Vĩnh, Bùi Thanh An...).)*

Ta có:

$$\pi = A + B + C = \frac{A}{2} + \frac{A}{2} + \frac{B}{4} + \frac{B}{4} + \frac{B}{4} + \frac{B}{4} + \underbrace{\frac{C}{9} + \dots + \frac{C}{9}}_{9} \ge 15\sqrt[15]{\frac{A^2B^4C^9}{4^5 \cdot 9^9}},$$

hay

$$\pi^{15} \ge 15^{15} \cdot \frac{A^2B^4C^9}{4^5 \cdot 9^9}.$$

Suy ra:

$$\pi^{15} \cdot AB^2 \ge 15^{15} \cdot \frac{A^3B^6C^9}{4^5 \cdot 9^9}.$$

Do vậy:

$$\frac{15^5 AB^2C^3}{4^{5/3} \cdot 9^3} \le \pi^5 \sqrt[3]{AB^2} = \pi^5 \cdot 4^{1/3}\sqrt[3]{A \cdot \frac{B}{2} \cdot \frac{B}{2}} \le \pi^5 \cdot 4^{1/3} \cdot \frac{A + B/2 + B/2}{3} = \frac{\pi^5 \cdot 4^{1/3}(A + B)}{3}.$$

Từ đó suy ra:

$$\frac{A + B}{AB^2C^3} \ge \left(\frac{15}{\pi}\right)^5 \cdot \frac{1}{16 \cdot 9^3}.$$

Do vậy $\min M = \left(\frac{15}{\pi}\right)^5 \cdot \frac{1}{16 \cdot 9^3}$, đạt được khi $A = \frac{2\pi}{15},\; B = \frac{4\pi}{15},\; C = \frac{9\pi}{15}$. — *N.V.M.*

## Bài 7/150

**Đề bài.** Giải và biện luận phương trình:

$$\sqrt[3]{\sin^2\left(x + \frac{\pi}{4}\right)} + \sqrt[3]{\cos^2\left(x + \frac{\pi}{4}\right)} = m\sqrt[3]{\cos^2 x} + \sqrt[3]{\frac{\cos 2x}{2}}.$$

*Lời giải (của Trần Mạnh Hiền, Đinh Văn Hùng, Lâm Đạo Tuấn, Trần Xuân Nhân, Trần Quốc Vĩnh...).*

Nhận xét rằng $\forall m,\; \cos x = 0$ không thỏa mãn phương trình. Chia hai vế của phương trình cho $\sqrt[3]{\frac{\cos^2 x}{2}}$:

$$\sqrt[3]{(1 + \operatorname{tg} x)^2} + \sqrt[3]{(1 - \operatorname{tg} x)^2} - \sqrt[3]{1 - \operatorname{tg}^2 x} = m\sqrt[3]{2}.$$

Đặt $\sqrt[3]{1 + \operatorname{tg} x} = u,\; \sqrt[3]{1 - \operatorname{tg} x} = v$ thì:

$$\begin{cases} u^2 + v^2 - uv = m\sqrt[3]{2}, \\ u^3 + v^3 = 2. \end{cases} \tag{*}$$

1. $m = 0$: phương trình vô nghiệm.
2. $m \ne 0$ thì:

$$(*) \iff \begin{cases} u^2 + v^2 - uv = m\sqrt[3]{2}, \\ u + v = \dfrac{2}{m\sqrt[3]{2}} \end{cases} \iff \begin{cases} v = \dfrac{\sqrt[3]{4}}{m} - u, \\ u^2 - \dfrac{\sqrt[3]{4}}{m}u + \dfrac{\sqrt[3]{2}(2 - m^3)}{3m^2} = 0. \end{cases}$$

Biệt thức $\Delta = \frac{2\sqrt[3]{2}(2m^3 - 1)}{3m^2}$ (với $\Delta$ của phương trình ẩn $u$, điều kiện tồn tại nghiệm thực là $2m^3 - 1 \ge 0 \iff m \ge \frac{1}{\sqrt[3]{2}}$):

- **a)** Khi $m < \frac{1}{\sqrt[3]{2}}$ phương trình vô nghiệm.
- **b)** Khi $m \ge \frac{1}{\sqrt[3]{2}}$ thì $\operatorname{tg} x = u_{1,2}^3 - 1 = \operatorname{tg}\alpha_{1,2} \iff x = \alpha_{1,2} + k\pi$, trong đó:
  $$u_{1,2} = \frac{\sqrt[3]{4}}{2m} \pm \frac{1}{2}\sqrt{\frac{2\sqrt[3]{2}(2m^3 - 1)}{3m^2}}.$$

— *N.V.M.*

## Bài 8/150

**Đề bài.** Cho tam giác $ABC$. Đường thẳng $d$ qua $A$ cắt $BC$ tại $H$, trên $AH$ lấy $O$ sao cho $AO = \frac{AH}{3}$. Nối $B$ với $O$ cắt $AC$ tại $R$. Nối $C$ với $O$ cắt $AB$ tại $S$. Các điểm $R', S'$ lần lượt là đối xứng của $R$ và $S$ qua $O$. Qua $R'$ ($S'$) kẻ đường thẳng song song với $AC$ ($AB$) cắt $AB$ tại $M$, cắt $BC$ tại $N$ (cắt $BC$ tại $P$, cắt $AC$ tại $Q$).

Xác định vị trí của $d$ để tổng diện tích hai tam giác đó là nhỏ nhất.

*Lời giải.* Đề không nói rõ «hai tam giác đó» là hai tam giác nào. Riêng bạn Đoàn Anh Trung (11CT PTTH Phan Bội Châu) có nêu thắc mắc đó. Hầu hết đã đoán đúng ý tác giả muốn nói $\triangle BMN$ và $\triangle CPQ$. Riêng lớp 10 CTL, ĐHSP Vinh gửi về 10 bài. Sau đây là bài giải của bạn Phan Long An, PTTH Lê Quí Đôn, Nha Trang.

Gọi $I$ là trung điểm $OH$. Khi đó $AO = OI = IH$. Khi đó $MN, PQ, AH$ đồng qui tại $I$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-02-bai8.svg' | relative_url }}" alt="Hình Bài 8/150: Tam giác ABC với các điểm O, I, R, S, R', S', M, N, P, Q">
  <figcaption>Hình Bài 8/150</figcaption>
</figure>

Gọi $PH = x,\; HN = y$, ta có $BP = 2x,\; NC = 2y,\; BC = a$. Vậy $3x + 3y = a$.

Gọi diện tích $BMN$ và $CPQ$ lần lượt là $S_1$ và $S_2$ và diện tích $ABC$ là $S$, ta có:

$$\begin{aligned}
\frac{S_1 + S_2}{S} &= \left(\frac{3x + y}{a}\right)^2 + \left(\frac{3y + x}{a}\right)^2 \\
&= \frac{1}{2}\left[\left(\frac{3x + y}{a} + \frac{3y + x}{a}\right)^2 + \left(\frac{3x + y}{a} - \frac{3y + x}{a}\right)^2\right] \\
&= \frac{1}{2}\left[\left(\frac{4(x + y)}{a}\right)^2 + \left(\frac{2(x - y)}{a}\right)^2\right].
\end{aligned}$$

Do $x + y = \frac{a}{3}$ không đổi và khi $H$ là trung điểm của $BC$ thì $x = y$, nên khi đó $\frac{S_1 + S_2}{S}$ nhỏ nhất, tức là $S_1 + S_2$ nhỏ nhất. — *N.Q.T.*

## Bài 9/150

**Đề bài.** Cho tam giác $ABC$ với các đường cao hạ từ hai đỉnh $A$ và $B$ cắt nhau tại $M$. Chứng minh rằng hai đường trung tuyến đi qua hai đỉnh $A$ và $B$ vuông góc với nhau khi và chỉ khi hình chiếu $M'$ của $M$ xuống đường trung tuyến đi qua đỉnh $C$ chia trong đường trung tuyến đó làm hai đoạn theo tỉ lệ $1 : 8$.

*Lời giải.* Gọi $AA'$ và $BB'$ là các đường cao kẻ từ đỉnh $A$ và $B$ của $\triangle ABC$; $AA_1, BB_1$ và $CC_1$ là các đường trung tuyến của $\triangle ABC$. Gọi $O$ là trung điểm của $MC$. Dễ thấy rằng các điểm $A', M'$ cùng nằm trên đường tròn $(K)$ tâm $O$, đường kính $MC$. Ta có:

$$\widehat{C_1AA'} = \widehat{C_1A'A} \quad (\text{hai góc đáy của }\triangle\text{ cân } AC_1A'),$$
$$\widehat{OA'C} = \widehat{OCA'} \quad (\text{hai góc đáy của }\triangle\text{ cân } OA'C).$$

Mà $\widehat{C_1AA'} = \widehat{OCA'}$ (góc có cạnh tương ứng vuông góc).

Nên $\widehat{C_1A'A} = \widehat{OA'C} \implies \widehat{C_1A'O} = 90^\circ$. Do đó $C_1A'$ là tiếp tuyến tại $A'$ của đường tròn $(K)$. Khi $\widehat{ACB} < 90^\circ$ ta có điểm $C_1$ và đường tròn $(K)$ nằm ở cùng một phía đối với tiếp tuyến của đường tròn $(K)$ tại $C$. Do vậy điểm $M'$ — giao điểm thứ hai của $CC_1$ với đường tròn $(K)$ — nằm trong đoạn $CC_1$. Trong trường hợp này:

$$C_1A'^2 = C_1M' \times C_1C. \tag{1}$$

**a)** Gọi $G$ là trọng tâm của $\triangle ABC$. Giả sử $AG \perp BG$. Khi đó:

$$\begin{aligned}
AB^2 = AG^2 + BG^2 &= \left(\frac{2}{3}AA_1\right)^2 + \left(\frac{2}{3}BB_1\right)^2 = \frac{4}{9}(AA_1^2 + BB_1^2) \\
&= \frac{4}{9}\left[\frac{AB^2 + AC^2 - BC^2/2}{2} + \frac{BC^2 + AB^2 - AC^2/2}{2}\right] = \frac{4AB^2 + AC^2 + BC^2}{9} \\
\implies 5AB^2 &= AC^2 + BC^2 \implies AB < \max(AC, BC) \implies \widehat{ACB} < 90^\circ.
\end{aligned}$$

Do vậy theo chứng minh trên, điểm $M'$ chia trong đoạn $CC_1$. Hơn nữa từ các tam giác vuông $AA'B$ và $AGB$ ta có:

$$C_1A' = C_1G = \frac{CC_1}{3}. \tag{2}$$

Từ (2) và (1) suy ra $C_1M' = \frac{CC_1}{9}$, hay $M'C_1 : M'C = 1 : 8$ (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-02-bai9.svg' | relative_url }}" alt="Hình Bài 9/150: Tam giác ABC với đường cao AA', BB' và trung tuyến AA1, BB1, CC1">
  <figcaption>Hình Bài 9/150</figcaption>
</figure>

**b)** Giả sử $M'$ chia trong $CC_1$ theo tỉ lệ $1 : 8$. Khi đó $M'C_1 = \frac{CC_1}{9}$ (3). Kết hợp (3) và (1) ta được:

$$C_1A' = \frac{CC_1}{3} \implies C_1A' = C_1G.$$

Mà $C_1A' = \frac{AB}{2}$ nên $C_1G = \frac{AB}{2}$.

Do đó $\triangle AGB$ vuông tại $G$, hay $AG \perp BG$ (đpcm).

*Nhận xét:* Tất cả các lời giải gửi tới đều không hoàn chỉnh. Tất cả các bạn đều không chú ý tới hai từ «chia trong» trong đề ra. Một số bạn chỉ chứng minh điều kiện cần, một số bạn khác chỉ chứng minh điều kiện đủ. — *N.K.M.*

## Bài 10/150

**Đề bài.** Qua một điểm $M$ bất kỳ thuộc một cạnh của hình lập phương có thể dựng được bao nhiêu mặt phẳng cắt hình lập phương đó sao cho thiết diện thu được là một hình vuông?

*Lời giải (của Nguyễn Việt Trung, 12CT, PTTH Lam Sơn, Thanh Hóa).*

Gọi hình lập phương là $A_1B_1C_1D_1.ABCD$ cạnh $a$. Không mất tính tổng quát ta giả sử $M$ thuộc $AA_1$. Trước hết ta nhận thấy rằng muốn thiết diện là hình vuông thì góc $M$ của thiết diện phải là góc vuông, tức là thiết diện có hai cạnh vuông góc với nhau tại $M$. Do góc nhị diện $AA_1$ là một góc vuông nên trong hai cạnh của thiết diện đi qua $M$ phải có ít nhất một cạnh vuông góc với $AA_1$ và do đó độ dài cạnh đó cũng phải bằng $a$.

Nếu $M$ là $A$ (hoặc $A_1$) thì trong các cạnh của hình vuông phải có cạnh là $AB$ hoặc $AD$, do đó thiết diện phải là $ABCD$. Nhưng khi đó có thể xem $M$ ở trên $AB$ hoặc $AA_1$ nên lại có thể thiết diện là $AA_1D_1D$ hoặc $AA_1B_1B$. Vậy là có $3$ thiết diện là hình vuông và nếu chỉ kể các thiết diện cắt hình lập phương thành hai phần ở hai phía thì không có thiết diện hình vuông nào qua một đỉnh của hình lập phương.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-02-bai10.svg' | relative_url }}" alt="Hình Bài 10/150: Hình lập phương A1B1C1D1.ABCD với điểm M trên cạnh AA1">
  <figcaption>Hình Bài 10/150</figcaption>
</figure>

Nếu $M$ ở phần trong của cạnh $AA_1$ thì lại khác. Kẻ $MM_1$ song song với $AD$ và $MM_2$ song song với $AB$. Do nhận xét trên, thiết diện hình vuông qua $M$ phải là $5$ hình vuông có các cạnh là $MM_1$ và $MM_2$, $MM_2$ và $ME$, $MM_2$ và $MF$, $MM_1$ và $MH$, $MM_1$ và $MK$ (và hai mặt $AA_1B_1B$ và $AA_1D_1D$). — *N.Q.T.*

## Bài 11/150

**Đề bài.** Giải hệ phương trình:

$$\begin{cases} \dfrac{xy}{x+y} = a, \\ \dfrac{yz}{y+z} = b, \\ \dfrac{zx}{z+x} = c \end{cases} \qquad \text{với } a, b, c \ne 0.$$

*Lời giải.* Do $a, b, c \ne 0$ nên hệ phương trình tương đương với:

$$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{a}, & (1) \\ \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{1}{b}, & (2) \\ \dfrac{1}{z} + \dfrac{1}{x} = \dfrac{1}{c}. & (3) \end{cases}$$

Từ (1), (2), (3) ta có $\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = \frac{1}{2}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)$; kết hợp với (2) ta có:

$$\frac{1}{x} = \frac{1}{2}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - \frac{1}{b} = \frac{1}{2}\left(\frac{1}{a} - \frac{1}{b} + \frac{1}{c}\right) = \frac{bc - ac + ab}{2abc}.$$

Tính toán tương tự ta cũng có:

$$\frac{1}{y} = \frac{ac + bc - ab}{2abc}, \qquad \frac{1}{z} = \frac{ab + ac - bc}{2abc}.$$

Vậy:
- Nếu có ít nhất $1$ trong $3$ số $bc - ac + ab,\; ac + bc - ab$ và $ab + ac - bc$ bằng $0$ thì hệ phương trình vô nghiệm.
- Nếu $3$ số đó đều khác $0$ thì hệ có nghiệm duy nhất:
  $$\begin{cases} x = \dfrac{2abc}{bc - ac + ab}, \\ y = \dfrac{2abc}{ac + bc - ab}, \\ z = \dfrac{2abc}{ab + ac - bc}. \end{cases}$$

*Nhận xét:* Các bạn Lê Thúy Hà, Nguyễn Quang Minh (8A PTCS Hồng Bàng, Hải Phòng), Hoàng Dương Lân (10A Ba Đình, Hà Nội) và Trần Quốc Vĩnh (PTCS Sa Đéc, Đồng Tháp) có lời giải tương đối tốt. — *T.V.T.*

## Bài 12/150

**Đề bài.** Dựng hai đường tròn tâm $O_1$ và $O_2$ biết hai tâm, phương $a$ của một tiếp tuyến chung trong và phương $b$ của một tiếp tuyến chung ngoài.

*Lời giải.*

**1) Phân tích:** Giả sử đã dựng được đường tròn $(O_1)$ tâm $O_1$ và đường tròn $(O_2)$ sao cho tiếp tuyến chung ngoài $EF \parallel b$, tiếp tuyến chung trong $QR \parallel a$.

Ta có $O_1E \perp EF$ và $O_2F \perp EF$, $O_1Q \perp QR$ và $O_2R \perp QR$. Mà $EF \parallel b,\; QR \parallel a$ nên $O_1E \perp b$ và $O_2F \perp b$, $O_1Q \perp a$ và $O_2R \perp a$.

Gọi $P$ là giao của $EF$ và $QR$. Dễ thấy rằng $O_1P$ và $O_2P$ lần lượt là phân giác của các góc $\widehat{EO_1Q}$ và $\widehat{FO_2R}$. Từ đó ta có cách dựng sau:

**2) Cách dựng:** Qua $O_1$ vẽ $2$ đường thẳng $e$ và $q$ theo thứ tự vuông góc với $b$ và $a$. Qua $O_2$ vẽ $2$ đường thẳng $f$ và $r$ theo thứ tự vuông góc với $b$ và $a$. Vẽ các đường phân giác của các góc tạo bởi các đường thẳng $e$ và $q$; $f$ và $r$. Chúng cắt nhau tạo thành hình chữ nhật $O_1PO_2S$. Qua $P$ vẽ $2$ đường thẳng $a'$ và $b'$ theo thứ tự song song với $a$ và $b$. Lấy $O_1$ làm tâm dựng đường tròn $(O_1)$ tiếp xúc với $a', b'$. Lấy $O_2$ làm tâm dựng đường tròn $(O_2)$ tiếp xúc với $a', b'$. Tiến hành tương tự đối với điểm $S$ ta được cặp đường tròn thứ hai.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/153/figures/fig-02-bai12.svg' | relative_url }}" alt="Hình Bài 12/150: Dựng hai đường tròn (O1), (O2) biết phương tiếp tuyến chung trong và ngoài">
  <figcaption>Hình Bài 12/150</figcaption>
</figure>

**3) Chứng minh:** Qua cách dựng thấy ngay rằng cặp đường tròn $(O_1), (O_2)$ thỏa mãn điều kiện đề bài.

**4) Biện luận:** Nếu $a \parallel b$ bài toán vô nghiệm. Nếu $a \perp b$ bài toán có $1$ nghiệm hình. Trong các trường hợp còn lại bài toán có $2$ nghiệm hình.

*Nhận xét:* Tất cả các bạn đều làm sai phần biện luận. — *N.K.M.*
