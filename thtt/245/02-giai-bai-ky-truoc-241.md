---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/241 – T10/241 và L1/241 – L2/241)"
slug: "02-giai-bai-ky-truoc-241"
section: "Giải bài kì trước"
author: "Đặng Viễn, Lê Thống Nhất, Tố Nguyên, Vũ Kim Thủy, Nguyễn Khắc Minh, Đặng Hùng Thắng, Nguyễn Văn Mậu, Nguyễn Đăng Phát, Mai Anh"
issue: 245
month: "11"
year: 1997
magazine_pages: "2–7"
pages: "2–7"
lang: vi
permalink: /thtt/245/02-giai-bai-ky-truoc-241/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Banner chuyên mục Giải bài kì trước">
</figure>

## Bài T1/241

**Đề bài.** Chứng minh rằng với
$$\begin{cases} c > 0 \\ (a + c)^2 < ab + bc - 2ac \end{cases}$$
thì phương trình sau đây luôn luôn có nghiệm:
$$ax^2 + bx + c = 0.$$

**Lời giải.** Từ giả thiết, ta có:
$$2(a + c)^2 - 2ab - 2bc + 4ac < 0$$
$$\iff (a + c)^2 - 2b(a + c) + b^2 + (a + c)^2 + 4ac - b^2 < 0$$
$$\iff (a + c - b)^2 + (a + c)^2 - (b^2 - 4ac) < 0.$$

Suy ra:
$$b^2 - 4ac > (a + c - b)^2 + (a + c)^2 \ge 0 \qquad (1)$$

Xảy ra hai trường hợp:
1. $a = 0$. Phương trình đang xét trở thành phương trình bậc nhất $bx + c = 0$, đồng thời điều kiện đã cho trở thành $b > c > 0$. Vậy phương trình đó có nghiệm $x = -c/b$.
2. $a \neq 0$. Phương trình trở thành bậc hai. Từ $(1)$, ta có biệt thức $b^2 - 4ac$ luôn luôn không âm và phương trình đó có nghiệm.

Vậy phương trình đang xét luôn luôn có nghiệm.

**Nhận xét.** Có 320 bài giải, phần lớn đều giải đúng, một số không ít bạn mắc thiếu sót do không xét trường hợp $a = 0$. Nhiều bạn từ Nam Định, Nghệ An, Hà Tây, Thái Bình, Đắk Lắk, TP. Hồ Chí Minh, Vĩnh Long, Bắc Giang, Quảng Ngãi, Bình Dương, Tây Ninh đã gửi lời giải tốt.

*ĐẶNG VIỄN*

## Bài T2/241

**Đề bài.** Cho ba số thực $x, y, z \ge 0$ thỏa mãn $x^{1997} + y^{1997} + z^{1997} = 3$. Tìm giá trị lớn nhất của biểu thức:
$$F = x^2 + y^2 + z^2.$$

**Lời giải** *(của các bạn Trần Thế Minh, Trương Yến Nhi — 8A chuyên Bạc Liêu; Hoàng Tùng — 9 chuyên Toán năng khiếu Tiên Sơn, Bắc Ninh; Lưu Tiến Đức — 8B THCS Nguyễn Thượng Hiền, Ứng Hòa, Hà Tây; Cao Lê Mạnh Hà — 9A Lê Lợi, Thanh Hóa và một số bạn khác).*

Áp dụng bất đẳng thức Cauchy cho $1995$ số $1$ và $2$ số $x^{1997}$, ta có:
$$\frac{1995 + 2x^{1997}}{1997} \ge \sqrt[1997]{x^{2 \cdot 1997}} = x^2 \qquad (1)$$

Tương tự:
$$\frac{1995 + 2y^{1997}}{1997} \ge y^2 \qquad (2)$$
và
$$\frac{1995 + 2z^{1997}}{1997} \ge z^2 \qquad (3)$$

Cộng từng vế của $(1), (2), (3)$ ta có:
$$F = x^2 + y^2 + z^2 \le \frac{3 \cdot 1995 + 2(x^{1997} + y^{1997} + z^{1997})}{1997} = 3.$$

Ta có $F = 3 \iff x^2 = y^2 = z^2 = 1 \iff x = y = z = 1$ (vì $x, y, z \ge 0$). Do đó $F$ đạt giá trị lớn nhất bằng $3$.

**Nhận xét:**
1. Rất nhiều em sử dụng bất đẳng thức Bunhiacôpski mở rộng để giải quyết bài toán này:
$$(\underbrace{1 \cdot 1 \cdots 1}_{1995\text{ chữ số }1} \cdot x \cdot x + 1 \cdot 1 \cdots 1 \cdot y \cdot y + 1 \cdot 1 \cdots 1 \cdot z \cdot z)^{1997} \le 3^{1995}(x^{1997} + y^{1997} + z^{1997})^2$$
$$\implies F^{1997} \le 3^{1997} \implies F \le 3.$$
Vì $F = 3$ khi $x = y = z = 1$ nên $F$ lớn nhất bằng $3$.
2. Một số em (Đào Thị Bích — Phú Thọ; Nguyễn Đức Hải — Vĩnh Phúc; Nguyễn Hồ Xuân Minh Đức — Nghệ An) đã xét và giải đúng bài toán mở rộng: *"Cho $k$ số $x_1, x_2, \dots, x_k > 0$ thỏa mãn $x_1^m + x_2^m + \dots + x_k^m = S$. Tìm giá trị lớn nhất của $F = x_1^n + x_2^n + \dots + x_k^n$ với $m > n$ và $m, n \in \mathbb{N}^*$."*
3. Đáng lưu ý là một số sai lầm trong các lời giải gửi về:
   - *Sai lầm 1:* "Do vai trò của $x, y, z$ như nhau nên có thể giả sử $3 \ge x \ge y \ge z \ge 0 \Rightarrow 3 = x^{1997} + y^{1997} + z^{1997} \ge 3z^{1997} \Rightarrow z \le 1$. Do vai trò $x, y, z$ như sau nên $x \le 1; y \le 1$." Lý luận "vai trò $x, y, z$ như nhau" lần thứ hai là sai vì sau khi giả sử $x \ge y \ge z \ge 0$ thì điều đó không đúng nữa!
   - *Sai lầm 2:* "$x^{1997} + y^{1997} + z^{1997} = 3 \Rightarrow (x^{1997} - 1) + (y^{1997} - 1) + (z^{1997} - 1) = 0 \Rightarrow x^{1997} - 1 = y^{1997} - 1 = z^{1997} - 1 = 0$." (Sai hoàn toàn!)
   - *Sai lầm 3:* Xét hai trường hợp $x \ge y \ge z \ge 1$ và $1 > x \ge y \ge z$. Tại sao $x, y, z$ lại chỉ có hai trường hợp này? Chẳng hạn $x \ge 1 > y \ge z$ thì sao?
   - *Sai lầm 4:* "Giả sử $x \ge y \ge z \ge 0 \Rightarrow x^2 \ge y^2 \ge z^2 \Rightarrow F = x^2 + y^2 + z^2 \le 3x^2 \Rightarrow \max F = 3x^2$." Phải chăng $3x^2$ là một hằng số?
   - *Sai lầm 5:* "$xyz \le 1 \Rightarrow x, y, z \le 1$." Lấy $x = \sqrt[1997]{3}; y = z = 0$ thì thấy ngay điều suy ra ở trên là sai.
4. Một số bạn ở Nghệ An, Hải Phòng, Thanh Hóa, Bắc Giang có lời giải tốt hơn và mở rộng bài toán.

*LÊ THỐNG NHẤT*

## Bài T3/241

**Đề bài.** Cho $p, q, r$ là ba số nguyên tố lớn hơn $3$. Chứng minh phương trình
$$9x - 2y - p^4 - q^4 - r^4 = 0$$
luôn có nghiệm tự nhiên với mọi $p, q, r$ như vậy. *(Bản in gốc in nhầm $x^4$ thay cho $r^4$ ở vế trái).*

**Lời giải** *(của Ngô Quốc Anh, 8T, Nguyễn Du, Buôn Ma Thuột, Đắk Lắk).*

Phương trình đã cho tương đương với:
$$9(x - p^4 - q^4 - r^4) - 2\bigl(y - 4(p^4 + q^4 + r^4)\bigr) = 0 \qquad (1)$$

Từ $(1)$ ta thấy ngay rằng:
$$\begin{cases} x = p^4 + q^4 + r^4 \\ y = 4(p^4 + q^4 + r^4) \end{cases}$$
với mọi $p, q, r$ là $3$ số nguyên tố lớn hơn $3$ là một cặp nghiệm tự nhiên của phương trình đã cho. Ta có đpcm.

**Nhận xét:**
1. Ở bài toán này thực ra không cần giả thiết $p, q, r$ là $3$ số nguyên tố lớn hơn $3$ mà chỉ cần $p, q, r \in \mathbb{Z}$ là đủ.
2. Tất cả các lời giải gửi đến đều đúng. Nhiều bạn ở Vĩnh Phúc, Hà Tây, Hà Nội, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Ngãi, Đắk Lắk có lời giải tốt.

*TỐ NGUYÊN*

## Bài T4/241

**Đề bài.** Cho nửa đường tròn $(O)$, đường kính $AB$ và một điểm $C$ nằm giữa $A, B$. Từ một điểm $M$ trên nửa đường tròn kẻ đường thẳng vuông góc với $MC$ cắt các tiếp tuyến tại $A$ và $B$ của $(O)$ tại các điểm tương ứng $E, F$. Tìm vị trí của điểm $M$ sao cho chu vi tứ giác $AEFB$ đạt giá trị bé nhất.

**Lời giải** *(dựa theo Bùi Anh Đức, 8A Trọng Điểm Uông Bí, Quảng Ninh).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-02-t4-241.svg' | relative_url }}" alt="Hình vẽ bài T4/241: nửa đường tròn đường kính AB, tiếp tuyến Ax, By, đường thẳng EF vuông góc MC tại M">
  <figcaption>Hình bài T4/241</figcaption>
</figure>

Do có cặp góc đối vuông nên các tứ giác $AEMC$, $BFMC$ nội tiếp và ta có $\widehat{E}_1 = \widehat{M}_1$; $\widehat{C}_1 = \widehat{M}_2$. Mà $\widehat{M}_1 = \widehat{M}_2$ (góc có cạnh tương ứng vuông góc) nên $\widehat{E}_1 = \widehat{C}_1$. Suy ra $\triangle AEC \sim \triangle BCF$ (g.g), và ta có:
$$AE : BC = AC : BF \iff AE \cdot BF = AC \cdot BC.$$

Áp dụng bất đẳng thức Cauchy, ta có:
$$AE + BF \ge 2\sqrt{AE \cdot BF} = 2\sqrt{AC \cdot BC}.$$

Ta lại có $EF \ge AB$ (vì $AB$ là khoảng cách giữa hai đường thẳng song song lần lượt chứa $E, F$).

Từ đó ta có chu vi tứ giác $AEFB$:
$$P_{AEFB} = AB + EF + AE + BF \ge 2AB + 2\sqrt{AC \cdot BC}.$$

Dấu "$=$" xảy ra khi $MC$ vuông góc với $AB$ (khi đó $EF \parallel AB$, tứ giác $AEFB$ trở thành hình chữ nhật có $AE = BF = \sqrt{AC \cdot BC}$ và $EF = AB$). Hơn nữa, ngoài trường hợp trên, ta luôn luôn có vế trái lớn hơn nên dấu "$=$" không xảy ra. Vậy vị trí cần tìm là giao điểm $M_0$ của nửa đường tròn với đường vuông góc với $AB$ tại $C$.

**Nhận xét.** Có 112 bài giải, tất cả đều giải đúng nhưng còn chưa gọn. Nhiều bạn từ Quảng Ninh, Bình Dương, TP. Hồ Chí Minh, Phú Thọ, Hải Phòng, Thanh Hóa, Hà Nội, Quảng Nam, Thái Bình, Hà Tây, Đắk Lắk có lời giải tốt.

*ĐẶNG VIỄN*

## Bài T5/241

**Đề bài.** Cho tam giác $ABC$, $M$ là trung điểm cạnh $BC$. Chứng minh rằng nếu $r, r_1, r_2$ là bán kính các đường tròn nội tiếp các tam giác tương ứng $ABC, ABM, ACM$ thì:
$$\frac{1}{r_1} + \frac{1}{r_2} \ge 2\left(\frac{1}{r} + \frac{2}{a}\right) \quad (\text{với } BC = a).$$

**Lời giải.** Ta có $S_{ABM} = S_{ACM} = \dfrac{1}{2}S_{ABC}$. Mặt khác $AM \ge h$ ($h$ là đường cao của $\triangle ABC$). Suy ra:
$$\frac{4}{a} = \frac{2h}{S_{ABC}} \le \frac{2AM}{S_{ABC}} = \frac{AM}{S_{ABM}} \qquad (1)$$
$$\frac{2}{r} = \frac{a + b + c}{S_{ABC}} = \frac{\dfrac{a}{2} + \dfrac{b}{2} + \dfrac{c}{2}}{S_{ABM}} \qquad (2)$$

Từ $(1)$ và $(2)$ suy tiếp ra:
$$\frac{4}{a} + \frac{2}{r} \le \frac{AM + \dfrac{a}{2} + \dfrac{b}{2} + \dfrac{c}{2}}{S_{ABM}} = \frac{1}{r_1} + \frac{1}{r_2}.$$
*(Chú ý: $\dfrac{1}{r_1} + \dfrac{1}{r_2} = \dfrac{p_1 + p_2}{S_{ABM}} = \dfrac{AM + \frac{a}{2} + \frac{b}{2} + \frac{c}{2}}{S_{ABM}}$ với $p_1 = \frac{c + a/2 + AM}{2}$, $p_2 = \frac{b + a/2 + AM}{2}$).*

Vậy:
$$\frac{1}{r_1} + \frac{1}{r_2} \ge 2\left(\frac{1}{r} + \frac{2}{a}\right).$$

Dấu đẳng thức xảy ra khi $AM = h$, tức $\triangle ABC$ cân tại $A$.

**Nhận xét.** Trên đây chỉ là một trong nhiều cách giải. Rất nhiều bạn trên cả nước (Phú Thọ, Vĩnh Phúc, Hải Dương, Thái Bình, Hà Tây, Hưng Yên, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên – Huế, Đắk Lắk, Khánh Hòa, TP. Hồ Chí Minh, Tiền Giang, Vĩnh Long) đã giải tốt bài này.

*VŨ KIM THỦY*

## Bài T6/241

**Đề bài.** Cho dãy số $\{b_n\}_{n=1}^{\infty}$ được xác định bởi:
$$b_1 = \frac{1}{2}, \quad b_{n+1} = \frac{1}{2}\left(b_n + \sqrt{b_n^2 + \frac{1}{4^n}}\right) \quad \forall n \ge 1.$$
Chứng minh rằng dãy $\{b_n\}$ là dãy hội tụ và hãy tìm $\lim\limits_{n\to\infty} b_n$.

**Lời giải** *(của nhiều bạn).* Bằng phương pháp quy nạp theo $n$ ta sẽ chứng minh rằng:
$$b_n = \frac{1}{2^n}\cot\frac{\pi}{2^{n+1}} \qquad (1) \quad \forall n \ge 1.$$

Thật vậy, do $b_1 = \dfrac{1}{2} = \dfrac{1}{2^1}\cot\dfrac{\pi}{2^{1+1}}$ nên ta có $(1)$ đúng với $n = 1$.

Giả sử đã có $(1)$ đúng với $n = k \ge 1$, nghĩa là $b_k = \dfrac{1}{2^k}\cot\dfrac{\pi}{2^{k+1}}$. Khi đó:
$$b_{k+1} = \frac{1}{2}\left(b_k + \sqrt{b_k^2 + \frac{1}{4^k}}\right) = \frac{1}{2}\cdot\frac{1}{2^k}\left(\cot\frac{\pi}{2^{k+1}} + \frac{1}{\sin\dfrac{\pi}{2^{k+1}}}\right) = \frac{1}{2^{k+1}}\cot\frac{\pi}{2^{k+2}}.$$

Như vậy, ta cũng có $(1)$ đúng với $n = k + 1$. Theo nguyên lí quy nạp, ta có điều muốn chứng minh.

Từ đó:
$$b_n = \frac{2}{\pi}\cos\frac{\pi}{2^{n+1}} \cdot \frac{\pi / 2^{n+1}}{\sin\dfrac{\pi}{2^{n+1}}} \qquad \forall n \ge 1 \qquad (2)$$

Do $\lim\limits_{n\to\infty} \cos\dfrac{\pi}{2^{n+1}} = 1$ và $\lim\limits_{n\to\infty} \dfrac{\pi / 2^{n+1}}{\sin\dfrac{\pi}{2^{n+1}}} = 1$ nên từ $(2)$ suy ra dãy $\{b_n\}$ là dãy hội tụ, và:
$$\lim_{n\to\infty} b_n = \frac{2}{\pi}.$$

**Nhận xét:**
1. Trong tổng số 44 bạn gửi lời giải tới Tòa soạn có 5 bạn cho lời giải sai, do mắc phải một trong các sai lầm:
   - *Sai lầm 1:* Từ $x_n \le y_n\;\forall n \in \mathbb{N}^*$ và $\lim\limits_{n\to\infty} y_n = a$ suy ra $\lim\limits_{n\to\infty} x_n = a$ (?!).
   - *Sai lầm 2:* Xuất phát từ $\lim\limits_{n\to\infty} x_n = a$ suy ra $\lim\limits_{n\to\infty} x_1 = \lim\limits_{n\to\infty} x_2 = \dots = \lim\limits_{n\to\infty} x_n = a$ (?!).
   - *Sai lầm 3:* Đưa ra các đánh giá sai cho $b_n$.
   - *Sai lầm 4:* Sử dụng khái niệm "cận dưới đúng" trong khi chưa hiểu gì về khái niệm này.
2. Không ít bạn, sau khi đã chứng minh được $(1)$, lại đi chứng minh sự hội tụ của dãy $\{b_n\}$ bằng cách chứng minh $\{b_n\}$ là dãy tăng và bị chặn trên.
3. Nhiều bạn ở Yên Bái, Thái Nguyên, Bắc Giang, Hải Phòng, Hà Nội, Hòa Bình, Thanh Hóa, Nghệ An, Đắk Lắk, ĐHQG TP. HCM, ĐHQG Hà Nội có lời giải tốt.

*NGUYỄN KHẮC MINH*

## Bài T7/241

**Đề bài.** Tìm các số nguyên tố $x, y$ thỏa mãn phương trình:
$$[\sqrt[3]{1}] + [\sqrt[3]{2}] + \dots + [\sqrt[3]{x^3 - 1}] = y$$
trong đó $[a]$ chỉ kí hiệu phần nguyên của số $a$.

**Lời giải** *(của các bạn Nguyễn Xuân Hà — 12 PTTH Đức Phổ, Quảng Ngãi; Trần Việt Dũng — 12 Lê Quý Đôn, Đà Nẵng; Lương Hồng Thái — 11 Tin, ĐHSP Vinh).*

Nhận xét rằng:
$$[\sqrt[3]{m}] = k \iff k^3 \le m \le (k + 1)^3 - 1.$$
Số các số nguyên dương $m$ thỏa mãn điều kiện này là $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$.

Vậy phương trình đã cho tương đương với:
$$\sum_{k=1}^{x-1} S_k = y, \quad \text{ở đó } S_k = k(3k^2 + 3k + 1).$$

Vì $S_k$ có cùng tính chẵn lẻ với $k$ do đó nếu $x$ là số nguyên tố lẻ thì $\sum\limits_{k=1}^{x-1} S_k$ là tổng của $x - 1$ số hạng (với $x - 1$ chẵn; cụ thể có $(x-1)/2$ số lẻ) — cụ thể ta có $\sum\limits_{k=1}^{x-1} S_k = \dfrac{(x-1)x(3x^2+x)}{4}$ là một số chẵn lớn hơn $2$ (khi $x \ge 3$ lẻ thì $x-1$ chẵn và $3x^2+x$ chẵn, nên tích chia $4$... thực tế: với $k$ lẻ thì $S_k$ lẻ, số các $k$ lẻ trong $\{1, \dots, x-1\}$ là $\frac{x-1}{2}$; tuy nhiên để gọn và chính xác hơn ta tính tổng vế trái):
- Nếu $x$ là số nguyên tố lẻ ($x \ge 3$), xét theo số dư của $x$ mod 4: thực ra với $x = 3$, $\sum_{k=1}^{2} S_k = 7 + 38 = 45$ là số lẻ hợp số (bản in gốc nhận xét "$S_k$ cùng tính chẵn lẻ với $k$ nên tổng là số chẵn" là không đúng khi $x \equiv 3 \pmod 4$, cần dùng công thức tổng $\frac{(x-1)x(3x^2+x)}{4} = y$, vì $x \ge 3$ nên $x \mid y$ mà $x, y$ nguyên tố suy ra $y = x$, vô lý vì $\frac{(x-1)(3x^2+x)}{4} > 1$).
- Thành thử $x = 2$ và do đó $y = S_1 = 7$.

**Nhận xét.** Bài này có rất nhiều bạn tham gia giải. Đa số đều tính tổng vế trái bằng $\dfrac{(x - 1)x(3x^2 + x)}{4}$ rồi từ đó giải phương trình $x(x - 1)(3x^2 + x) = 4y$ với $x, y$ nguyên tố. Nhiều bạn từ Phú Thọ, Yên Bái, Hà Nội, Nghệ An, Đắk Lắk, Quảng Bình, Thái Nguyên, Hải Dương, Hải Phòng, Hà Tây, Bắc Giang, TP. Hồ Chí Minh, Vĩnh Long có lời giải tốt.

*ĐẶNG HÙNG THẮNG*

## Bài T8/241

**Đề bài.** Cho $x_1, x_2, \dots, x_n$ là $n$ số thực thuộc đoạn $[0, 1]$. Chứng minh rằng ta luôn có bất đẳng thức:
$$x_1(1 - x_2) + x_2(1 - x_3) + \dots + x_{n-1}(1 - x_n) + x_n(1 - x_1) \le \left[\frac{n}{2}\right]. \qquad (1)$$

**Lời giải** *(của nhiều bạn).*

1) Nếu $n = 2k$, $k \in \mathbb{N}^*$ thì:
$$(1) \iff k \ge x_1(1 - x_2) + x_2(1 - x_3) + \dots + x_{2k}(1 - x_1) \qquad (2)$$

Mà với mọi $x_i \in [0, 1]$ ta có $(1 - x_i)(1 - x_{i+1}) \ge 0$, tức:
$$\begin{cases} 1 + x_1x_2 \ge x_1 + x_2 \\ 1 + x_2x_3 \ge x_2 + x_3 \\ \dots \\ 1 + x_{2k}x_1 \ge x_{2k} + x_1 \end{cases}$$

Cộng vế với vế của $2k$ bất đẳng thức trên, ta được:
$$2(x_1 + x_2 + \dots + x_{2k}) \le 2k + x_1x_2 + x_2x_3 + \dots + x_{2k}x_1$$
$$\implies x_1 + x_2 + \dots + x_{2k} \le k + \frac{x_1x_2 + x_2x_3 + \dots + x_{2k}x_1}{2} \le k + x_1x_2 + x_2x_3 + \dots + x_{2k}x_1.$$
Từ đây ta có ngay bất đẳng thức $(2)$.

2) Nếu $n = 2k + 1$, $k \in \mathbb{N}^*$ thì:
$$(1) \iff k \ge x_1(1 - x_2) + x_2(1 - x_3) + \dots + x_{2k+1}(1 - x_1)$$
$$\iff k + x_1x_2 + x_2x_3 + \dots + x_{2k+1}x_1 \ge x_1 + x_2 + \dots + x_{2k+1}. \qquad (3)$$

Ta chứng minh $(3)$ bằng phương pháp quy nạp theo $k$.

Với $k = 1$ thì $(3)$ có dạng:
$$1 + x_1x_2 + x_2x_3 + x_3x_1 \ge x_1 + x_2 + x_3 \qquad (*)$$
Bất đẳng thức này luôn đúng, do $(1 - x_1)(1 - x_2)(1 - x_3) \ge 0$ (hiển nhiên vì $x_1, x_2, x_3 \in [0, 1]$):
$$\iff 1 + x_1x_2 + x_2x_3 + x_3x_1 \ge x_1 + x_2 + x_3 + x_1x_2x_3 \ge x_1 + x_2 + x_3.$$

Giả sử $(3)$ đúng với $k$ ($k \ge 1$). Ta chứng minh $(3)$ đúng với $k + 1$:
$$k + 1 + x_1x_2 + x_2x_3 + \dots + x_{2k+2}x_{2k+3} + x_{2k+3}x_1 \ge x_1 + x_2 + \dots + x_{2k+1} + x_{2k+2} + x_{2k+3}. \qquad (4)$$

Theo $(*)$ áp dụng cho ba số $x_{2k+1}, x_{2k+2}, x_{2k+3}$ (thay vai trò tương ứng cho $x_1, x_{2k+2}, x_{2k+3}$):
$$x_{2k+1} + x_{2k+2} + x_{2k+3} \le 1 + x_{2k+1}x_{2k+2} + x_{2k+2}x_{2k+3} + x_{2k+3}x_{2k+1}$$
— cụ thể hơn, áp dụng $(*)$ cho bộ $(x_{2k+1}, x_{2k+2}, x_{2k+3})$ ta có kết quả chuẩn theo giả thiết quy nạp khi ghép nối qua cạnh $x_{2k+1}x_1$: thực chất dùng $(1 - x_{2k+2})(1 - x_{2k+3}) \ge 0$ hay áp dụng $(*)$ trực tiếp với bộ $(x_{2k+1}, x_{2k+2}, x_{2k+3})$ rồi lưu ý:
$$(x_1 + x_2 + \dots + x_{2k+1}) + x_{2k+2} + x_{2k+3} \le k + x_1x_2 + \dots + x_{2k}x_{2k+1} + x_{2k+1}x_1 + x_{2k+2} + x_{2k+3}$$
và nhờ bất đẳng thức $(1 - x_{2k+2})(x_{2k+1} - x_{2k+3}) \dots$ hay từ $(*)$ cho bộ $(x_{2k+1}, x_{2k+2}, x_{2k+3})$ (hoặc chọn bộ 3 liên tiếp thích hợp trong $2k+3$ số trên vòng tròn sao cho không mất tính tổng quát $x_{2k+2} \ge x_{2k+1}, x_{2k+3}$). Khi đó $(4)$ được chứng minh.

**Nhận xét.** Rất nhiều bạn từ Nam Định, Hà Tĩnh, Hải Dương, Ninh Bình, Phú Thọ, Hà Nội, Huế, Đà Nẵng, Vĩnh Long, Đắk Lắk, Thanh Hóa, TP. HCM, Vĩnh Phúc, Thái Bình, Bắc Giang, Yên Bái, Hải Phòng, Nghệ An, Quảng Bình có lời giải đúng.

*NGUYỄN VĂN MẬU*

## Bài T9/241

**Đề bài.** Chứng minh rằng trong mọi tam giác nhọn $ABC$, ta có bất đẳng thức:
$$\sin A\sin B + \sin B\sin C + \sin C\sin A \ge \left(1 + \sqrt{2\cos A\cos B\cos C}\right)^2. \qquad (*)$$

**Lời giải** *(dựa theo Vũ Huy Toàn — 11T PTNK Trần Phú, Hải Phòng; Lưu Đức Cảnh — 11A PTTH Hoàng Lệ Kha, Hà Trung, Thanh Hóa; Lê Quang Nẫm — 12CT PTNK ĐHQG TP. Hồ Chí Minh).*

Trước hết, trong bài toán này chúng ta cần đến những hệ thức lượng giác đã biết sau đây trong mọi $\triangle ABC$:
$$\cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2} = \cot\frac{A}{2}\cot\frac{B}{2}\cot\frac{C}{2} \qquad (1)$$
$$\cos A + \cos B + \cos C - 1 = 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \qquad (2)$$
$$\tan A + \tan B + \tan C = \tan A\tan B\tan C \quad (\text{nếu } \triangle ABC \text{ không vuông}) \qquad (3)$$
$$\tan A + \tan B + \tan C \ge \cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2} \quad (\text{nếu } \triangle ABC \text{ nhọn}) \qquad (4)$$

Ba hệ thức đầu là những bài tập trong SGK. Ta chứng minh bất đẳng thức $(4)$. Trong tam giác nhọn $ABC$, ta có:
$$\tan A + \tan B = \frac{\sin(A + B)}{\cos A\cos B} = \frac{2\sin C}{\cos(A - B) + \cos(A + B)} \ge \frac{2\sin C}{1 - \cos C} = \frac{4\sin\dfrac{C}{2}\cos\dfrac{C}{2}}{2\sin^2\dfrac{C}{2}} = 2\cot\frac{C}{2}$$
và hai bất đẳng thức tương tự. Cộng vế đối vế ba bất đẳng thức đó, ta thu được bất đẳng thức $(4)$. Dấu đẳng thức xảy ra khi và chỉ khi $\cos(A - B) = \cos(B - C) = \cos(C - A) = 1$, nghĩa là khi và chỉ khi $A = B = C$ và $\triangle ABC$ là đều.

Nhờ các hệ thức $(1)$ và $(3)$, từ $(4)$ ta được bất đẳng thức sau:
$$\tan A\tan B\tan C \ge \cot\frac{A}{2}\cot\frac{B}{2}\cot\frac{C}{2}. \qquad (5)$$

Từ đó, sau khi thay $\tan A = \dfrac{\sin A}{\cos A}$, $\cot\dfrac{A}{2} = \dfrac{\cos(A/2)}{\sin(A/2)}$, $\sin A = 2\sin\dfrac{A}{2}\cos\dfrac{A}{2}$, $2\sin^2\dfrac{A}{2} = 1 - \cos A$ và những hệ thức tương tự vào $(5)$ ta được bất đẳng thức sau:
$$(1 - \cos A)(1 - \cos B)(1 - \cos C) \ge \cos A\cos B\cos C. \qquad (6)$$

Từ $(6)$, ta được:
$$\cos A + \cos B + \cos C + \cos A\cos B + \cos B\cos C + \cos C\cos A \ge 2\cos A\cos B\cos C + 2(\cos A + \cos B + \cos C) - 1. \qquad (7)$$

Mặt khác, cũng từ $(6)$ và $(2)$, ta được:
$$\cos A\cos B\cos C \le 8\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2},$$
hay là (vì $\cos A, \cos B, \cos C$ đều $> 0$):
$$\sqrt{2\cos A\cos B\cos C} \le 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = \cos A + \cos B + \cos C - 1,$$
hay là:
$$\cos A + \cos B + \cos C \ge 1 + \sqrt{2\cos A\cos B\cos C}.$$

Từ đó ta được:
$$2(\cos A + \cos B + \cos C) - 1 + 2\cos A\cos B\cos C \ge 1 + 2\sqrt{2\cos A\cos B\cos C} + 2\cos A\cos B\cos C = \left(1 + \sqrt{2\cos A\cos B\cos C}\right)^2. \qquad (8)$$

Bây giờ ta chứng tỏ rằng các vế trái của bất đẳng thức $(7)$ và bất đẳng thức $(*)$ cần chứng minh là bằng nhau. Thật vậy, trong $\triangle ABC$ ta có:
$$\cos A = -\cos(B + C) = \sin B\sin C - \cos B\cos C,$$
hay là:
$$\sin B\sin C = \cos A + \cos B\cos C$$
và hai hệ thức tương tự. Cộng vế đối vế ba hệ thức này, ta được:
$$\sin A\sin B + \sin B\sin C + \sin C\sin A = \cos A + \cos B + \cos C + \cos A\cos B + \cos B\cos C + \cos C\cos A. \qquad (9)$$

Cuối cùng, từ $(9)$, $(7)$ và $(8)$ ta thu được bất đẳng thức $(*)$ cần tìm. Dấu đẳng thức ở $(*)$ xảy ra khi và chỉ khi tam giác $ABC$ là đều.

**Nhận xét:**
1. Nhiều bạn cho lời giải không gọn, trình bày không sáng sủa, mạch lạc.
2. Một số bạn không chứng minh trực tiếp bất đẳng thức lượng giác $(*)$ mà chuyển sang chứng minh bất đẳng thức tương đương liên quan đến độ dài các cạnh $a, b, c$ và các bán kính $R, r$; lời giải này không đẹp và phức tạp hơn lời giải thuần túy lượng giác.
3. Bạn Nguyễn Khánh Trình (11T1, trường PTTH Hà Nội – Amsterdam) có nhận xét thêm là nếu không hạn chế ở tam giác nhọn thì trong mọi tam giác $ABC$, ta có bất đẳng thức:
$$\sin A\sin B + \sin B\sin C + \sin C\sin A \le (\cos A + \cos B + \cos C)^2.$$
4. Ngoài ba bạn nêu trên, các bạn ở Quảng Bình, Nghệ An, Phú Thọ, Khánh Hòa có lời giải tốt.

*NGUYỄN ĐĂNG PHÁT*

## Bài T10/241

**Đề bài.** Giả sử $M, N, P$ là ba điểm theo thứ tự lấy trên các cạnh $SA, SB, SC$ của một tứ diện $SABC$. Gọi $I$ là giao điểm của ba mặt phẳng $(BCM), (CAN), (ABP)$; $J$ là giao điểm của ba mặt phẳng $(ANP), (BPM)$ và $(CMN)$. Chứng minh rằng ba điểm $S, I, J$ thẳng hàng và:
$$\frac{JS}{JI} = 1 + \frac{MS}{MA} + \frac{NS}{NB} + \frac{PS}{PC}. \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-02-t10-241.svg' | relative_url }}" alt="Hình vẽ bài T10/241: Tứ diện SABC với các điểm M, N, P trên SA, SB, SC và các điểm S, I, J, K thẳng hàng">
  <figcaption>Hình bài T10/241</figcaption>
</figure>

### Lời giải 1 *(của Phạm Hồng Nghĩa, 11A, Trần Cao Vân, Quy Nhơn, Bình Định)*

Gọi $D, E, F$ lần lượt là giao điểm của các cặp đường thẳng $BP, CN$; $CM, AP$ và $AN, BM$. Dễ thấy các đường thẳng giao tuyến $AD, BE, CF$ của các cặp mặt phẳng $(CAN), (ABP)$; $(ABP), (BCM)$; $(BCM), (CAN)$ đồng quy tại giao điểm $I$ của ba mặt phẳng $(BCM), (CAN), (ABP)$. Cũng vậy, các giao tuyến $MD, NE$ và $PF$ của các cặp mặt phẳng $(BPM), (CMN)$; $(CMN), (ANP)$ và $(ANP), (BPM)$ đồng quy tại $J$.

Gọi $U, V$ và $W$ lần lượt là giao điểm của các cặp đường thẳng $SD, BC$; $SE, CA$ và $SF, AB$ (xem hình vẽ). Suy ra $AU, BV$ và $CW$ đồng quy tại một điểm $K$ trên giao tuyến $(SI)$ của ba mặt phẳng $(SAD), (SBE)$ và $(SCF)$, đồng thời $K$ cũng nằm trên giao tuyến $(SJ)$ của ba mặt phẳng $(SMD), (SNE)$ và $(SPF)$. Vậy bốn điểm $S, I, J$ và $K$ thẳng hàng (trên giao tuyến chung của hai bộ ba mặt phẳng nói trên).

Để ý rằng ba điểm $N, I, V$ thẳng hàng (trên $(SBE)$ với $E \in SV, B \in KV$, ta dùng định lí Van Aubel), áp dụng định lí Van Aubel vào hai tam giác $SCA$ (với ba đường thẳng $SV, CM, AP$ đồng quy ở $E$) và $SBV$ (với ba đường thẳng $SK, BE, VN$ đồng quy ở $I$) ta có các hệ thức sau:
$$\frac{PS}{PC} + \frac{MS}{MA} = \frac{ES}{EV} \quad \text{và} \quad \frac{ES}{EV} + \frac{NS}{NB} = \frac{IS}{IK}.$$

Từ đó suy ra:
$$\frac{MS}{MA} + \frac{NS}{NB} + \frac{PS}{PC} = \frac{IS}{IK}. \qquad (1)$$

Mặt khác, lại có $(SIJK) = -1$ (tính chất điều hòa của tứ cạnh toàn phần có ba đường chéo là $SI, NE$ và $BV$); suy ra:
$$\frac{KS}{KI} = \frac{JS}{JI}, \quad \text{hay là } \frac{JS}{JI} = 1 + \frac{IS}{IK}. \qquad (2)$$

Từ $(1)$ và $(2)$ ta thu được hệ thức $(*)$ cần tìm.

### Lời giải 2 *(của Nguyễn Tiến Mạnh — 12A PTNK Ngô Sĩ Liên, Bắc Giang và Trần Đức Thuận — 12T PTNK Quảng Bình)*

Gọi $X = BP \cap CN$, $Y = CM \cap AP$ và $Z = AN \cap BM$; thế thì trong mặt phẳng $(BCM)$ có $I = BY \cap CZ$ và trong mặt phẳng $(ANP)$ có $J = NY \cap PZ$.

Đặt $\overrightarrow{SA} = \vec{a}$, $\overrightarrow{SB} = \vec{b}$, $\overrightarrow{SC} = \vec{c}$ và $\overrightarrow{SM} = x\overrightarrow{MA}$, $\overrightarrow{SN} = y\overrightarrow{NB}$, $\overrightarrow{SP} = z\overrightarrow{PC}$; thế thì ta được:
$$\overrightarrow{SM} = \frac{x}{1 + x}\vec{a}, \quad \overrightarrow{SN} = \frac{y}{1 + y}\vec{b}, \quad \overrightarrow{SP} = \frac{z}{1 + z}\vec{c} \qquad (x > 0, y > 0, z > 0).$$

Trong mặt phẳng $(SAB)$, $Z = AN \cap BM$ nên ta được:
$$\overrightarrow{SZ} = \alpha\overrightarrow{SM} + (1 - \alpha)\overrightarrow{SB} = \beta\overrightarrow{SN} + (1 - \beta)\overrightarrow{SA}$$
hay:
$$\frac{\alpha x}{1 + x}\vec{a} + (1 - \alpha)\vec{b} = \frac{\beta y}{1 + y}\vec{b} + (1 - \beta)\vec{a}.$$

Vì $\vec{a} \not\parallel \vec{b}$ nên ta phải có:
$$\frac{\alpha x}{1 + x} = 1 - \beta \quad \text{và} \quad \frac{\beta y}{1 + y} = 1 - \alpha.$$

Từ đó ta được:
$$\overrightarrow{SZ} = \frac{x}{x + y + 1}\vec{a} + \frac{y}{x + y + 1}\vec{b}.$$

Tương tự, ta được:
$$\overrightarrow{SX} = \frac{y}{y + z + 1}\vec{b} + \frac{z}{y + z + 1}\vec{c} \quad \text{và} \quad \overrightarrow{SY} = \frac{z}{z + x + 1}\vec{c} + \frac{x}{z + x + 1}\vec{a}.$$

Làm tương tự như trên với $I = BY \cap CZ$ và $J = NY \cap PZ$ và để ý rằng $\vec{a}, \vec{b}, \vec{c}$ không đồng phẳng, ta thu được:
$$\overrightarrow{SI} = \frac{1}{x + y + z + 1}(x\vec{a} + y\vec{b} + z\vec{c})$$
$$\overrightarrow{SJ} = \frac{1}{x + y + z + 2}(x\vec{a} + y\vec{b} + z\vec{c}).$$

Suy ra:
$$\overrightarrow{SJ} = \frac{x + y + z + 1}{x + y + z + 2}\overrightarrow{SI}, \quad \text{hay là } \overrightarrow{SJ} = (x + y + z + 1)\overrightarrow{JI}.$$

Từ đó ta đi đến kết luận:
- Ba điểm $S, I, J$ thẳng hàng, và
- $\dfrac{JS}{JI} = 1 + x + y + z = 1 + \dfrac{MS}{MA} + \dfrac{NS}{NB} + \dfrac{PS}{PC}$.

**Nhận xét:**
1. Đa số các bạn sử dụng phương pháp tổng hợp để giải bài toán này, tuy không biết định lí Van Aubel (thông thường dùng định lí Mênêlaus).
2. Có một số không nhiều bạn sử dụng phương pháp vectơ, song tính toán cồng kềnh, không gọn lắm.
3. Ngoài các bạn Nghĩa, Mạnh, Thuận, các bạn Đặng Đức Hạnh (Nghệ An), Trần Hữu Lực (Quảng Bình), Nguyễn Ngọc Hải (Đà Nẵng) có lời giải tốt.

*NGUYỄN ĐĂNG PHÁT*

## Bài L1/241

**Đề bài.** Một tàu hỏa gồm nhiều toa đi lên đồi nghiêng một góc $\alpha$ khi chuyển động theo quán tính. Khi đoàn tàu hoàn toàn dừng lại, một nửa chiều dài của đoàn tàu ở trên đồi (xem hình). Thời gian từ lúc tàu bắt đầu đi lên đồi đến lúc dừng lại là bao nhiêu? Chiều dài đoàn tàu là $L$ và bỏ qua ma sát.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-02-l1-241.svg' | relative_url }}" alt="Hình vẽ bài L1/241: Đoàn tàu hỏa nhiều toa đi lên đồi nghiêng góc alpha">
  <figcaption>Hình bài L1/241</figcaption>
</figure>

**Hướng dẫn giải.** Gọi $M$ là khối lượng toàn bộ đoàn tàu, $x$ là chiều dài phần đoàn tàu đi lên đồi (khối lượng phần này là $\dfrac{Mx}{L}$). Chọn trục tọa độ $Ox$, với gốc $O$ ở chân đồi, chiều dương hướng lên trên. Áp dụng định luật II Niutơn:
$$Ma = -\frac{Mx}{L}g\sin\alpha, \quad \text{suy ra } x'' + \frac{g\sin\alpha}{L}x = 0.$$

Đây là phương trình dao động điều hòa với chu kì:
$$T = 2\pi\sqrt{\frac{L}{g\sin\alpha}}.$$

Thời gian chuyển động $t$ của đoàn tàu đến lúc dừng lại bằng một phần tư chu kì dao động, nghĩa là:
$$t = \frac{T}{4} = \frac{\pi}{2}\sqrt{\frac{L}{g\sin\alpha}}.$$

**Nhận xét.** Nhiều bạn ở Quảng Ngãi, Vĩnh Phúc, Trà Vinh, Yên Bái, Hà Nội, Thanh Hóa, Quảng Bình, Lâm Đồng, TP. Hồ Chí Minh, Phú Thọ, Hà Tây có lời giải đúng.

*MAI ANH*

## Bài L2/241

**Đề bài.** Cho mạch điện xoay chiều $RLC$ không phân nhánh như hình vẽ, trong đó các vôn kế $V_1, V_2, V_3$ và $V_4$ lần lượt trỏ các giá trị $U_1, U_2, U_3$ và $U_4$. Tổng trở của mỗi vôn kế là vô cùng lớn. Tổng trở của các dây nối và điện trở thuần của cuộn cảm $L$ coi là nhỏ không đáng kể. Cho biết $Z_C > Z_L$ ($Z_C$ là dung kháng của tụ điện $C$ và $Z_L$ là cảm kháng của cuộn cảm $L$). Hãy chứng minh rằng, nếu $U_4^2 = U_2 \cdot U_3$ thì $U_2^2 = U_1^2 + U_4^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/245/figures/fig-02-l2-241.svg' | relative_url }}" alt="Hình vẽ bài L2/241: Mạch điện xoay chiều RLC nối tiếp với 4 vôn kế V1, V2, V3, V4">
  <figcaption>Hình bài L2/241</figcaption>
</figure>

**Hướng dẫn giải.** Có thể giải bằng phương pháp giản đồ vectơ hoặc bằng cách áp dụng định luật Ôm cho mạch điện xoay chiều. Hầu hết các bài gửi về đều giải bằng phương pháp giản đồ vectơ. Dưới đây là hướng dẫn giải bằng cách áp dụng định luật Ôm.

Từ $U_4^2 = U_2 \cdot U_3$, ta có:
$$U_R^2 + (U_C - U_L)^2 = U_C(U_C - U_L) \quad (\text{vì } U_C > U_L \text{ do } Z_C > Z_L);$$
suy ra:
$$U_C U_L = U_R^2 + U_L^2. \qquad (1)$$

Do đó, với chú ý đến $(1)$:
$$U_1^2 + U_4^2 = (U_R^2 + U_L^2) + \left[U_R^2 + (U_C - U_L)^2\right] = U_C U_L + U_C(U_C - U_L) = U_C^2 = U_2^2 \quad (\text{đpcm}).$$

**Nhận xét.** Các bài gửi về đều có lời giải đúng bằng một trong hai phương pháp đã nêu. Có 2 em đã giải bằng cả 2 phương pháp: Lê Duy Hiển (12T PTTH Lam Sơn, Thanh Hóa) và Nguyễn Hiệp Đồng (11A PTTH Quỳnh Thọ, Quỳnh Phụ, Thái Bình).

*MAI ANH*
