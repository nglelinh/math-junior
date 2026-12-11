---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 266)"
slug: "14-giai-bai-ky-truoc-266"
section: "Giải bài kì trước"
author: "Tòa soạn TH&TT"
issue: 270
month: "12"
year: 1999
magazine_pages: "16–23"
pages: "16–23"
lang: vi
permalink: /thtt/270/14-giai-bai-ky-truoc-266/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/266

*Tìm mọi nghiệm nguyên của hệ phương trình:*
$$\begin{cases} 2x^3 - 7x^2 + 8x - 2 = y \\ 2y^3 - 7y^2 + 8y - 2 = z \\ 2z^3 - 7z^2 + 8z - 2 = x \end{cases}$$
*(Lưu ý: bản in gốc ghi nhầm hệ số đầu phương trình thứ ba là $3z^3$, thực chất là $2z^3$ như trong lời giải.)*

**Lời giải.** Giả sử $x = a$, $y = b$, $z = c$ là nghiệm nguyên của hệ phương trình trên. Đặt $f(t) = 2t^3 - 7t^2 + 8t - 2$. Ta có $f(a) = b$, $f(b) = c$, $f(c) = a$.

Xét trường hợp $a, b, c$ đôi một khác nhau, lúc đó $a - b \ne 0$, $b - c \ne 0$, $c - a \ne 0$. Từ hằng đẳng thức $x^n - y^n = (x - y)(x^{n-1} + \dots + y^{n-1})$ suy ra:
$$f(a) - f(b) \;\vdots\; |a - b|, \quad f(b) - f(c) \;\vdots\; |b - c|, \quad f(c) - f(a) \;\vdots\; |c - a|,$$
do đó $b - c = k(a - b)$, $c - a = m(b - c)$, $a - b = n(c - a)$ với $k, m, n$ là các số nguyên. Suy ra:
$$(b - c)(c - a)(a - b) = kmn(a - b)(b - c)(c - a) \Rightarrow kmn = 1$$
$\iff$ trong $3$ số $k, m, n$ có $1$ số hoặc cả $3$ số bằng $1$, từ đó $a = b = c$, mâu thuẫn.

Vậy hệ phương trình trên nếu có nghiệm nguyên $x, y, z$ thì $x = y = z$. Biến đổi phương trình $2x^3 - 7x^2 + 8x - 2 = x$ thành:
$$(x - 1)(x - 2)\left(x - \frac{1}{2}\right) = 0.$$
Phương trình này có $2$ nghiệm nguyên $x = 1$, $x = 2$.  
**Kết luận:** Hệ phương trình trên có $2$ nghiệm nguyên $(x, y, z)$ là $(1, 1, 1)$ và $(2, 2, 2)$.

**Nhận xét.** Hơn $300$ bạn gửi thư về đã giải được bài này, tuy nhiên $3/4$ số các bạn quên giả sử $a, b, c$ là nghiệm nguyên và phân biệt nhau. Ta có thể giải bài toán tương tự với $f(t)$ là đa thức hệ số nguyên. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Tây, Bắc Ninh, Hà Nội, Nam Định, Hải Dương, Hải Phòng, Quảng Ninh, Thanh Hóa, Nghệ An, Hà Tĩnh, Đà Nẵng, Quảng Ngãi, Khánh Hòa, Gia Lai, Đắc Lắc, TP. Hồ Chí Minh, Bà Rịa – Vũng Tàu có lời giải đúng và gọn.

*VIỆT HẢI*

---

## Bài T2/266

*Giả sử các số thực $x, y, z, t$ thỏa mãn điều kiện $a(x^2 + y^2) + b(z^2 + t^2) = 1$, trong đó $a, b$ là hai số dương cho trước. Tìm giá trị lớn nhất của biểu thức $(x + z)(y + t)$.*

**Lời giải.**

**Cách 1.** Do $a, b > 0$ nên từ giả thiết ta có:
$$\frac{x^2}{b} + \frac{z^2}{a} + \frac{y^2}{b} + \frac{t^2}{a} = \frac{1}{ab}.$$
Áp dụng bất đẳng thức Bunhiacôpski ta có:
$$(b + a)\left(\frac{x^2}{b} + \frac{z^2}{a}\right) \ge (x + z)^2, \qquad (1)$$
$$(b + a)\left(\frac{y^2}{b} + \frac{t^2}{a}\right) \ge (y + t)^2. \qquad (2)$$
Cộng từng vế của $(1)$ và $(2)$ nhận được:
$$(x + z)^2 + (y + t)^2 \le (b + a)\left(\frac{x^2}{b} + \frac{z^2}{a} + \frac{y^2}{b} + \frac{t^2}{a}\right) = \frac{b + a}{ab}. \qquad (3)$$
Vì $(x + z)^2 + (y + t)^2 \ge 2(x + z)(y + t) \quad (4)$, từ $(3)$ và $(4)$ suy ra:
$$(x + z)(y + t) \le \frac{b + a}{2ab}. \qquad (5)$$
Bất đẳng thức $(5)$ trở thành đẳng thức $\iff$ $(1), (2), (4)$ đồng thời trở thành đẳng thức:
$$\begin{cases} \dfrac{x}{b} = \dfrac{z}{a} \\[4pt] \dfrac{y}{b} = \dfrac{t}{a} \\[4pt] x + z = y + t \end{cases} \iff \begin{cases} x = y \\ z = t = \dfrac{ax}{b}. \end{cases}$$
Kết hợp với giả thiết, ta có:
$$x = y = \sqrt{\frac{b}{2a(a + b)}} \;\text{ và }\; z = t = \sqrt{\frac{a}{2b(a + b)}}$$
hoặc
$$x = y = -\sqrt{\frac{b}{2a(a + b)}} \;\text{ và }\; z = t = -\sqrt{\frac{a}{2b(a + b)}}.$$
Vậy giá trị lớn nhất của $(x + z)(y + t)$ là $\dfrac{b + a}{2ab}$ khi $x, y, z, t$ nhận các giá trị trên.

**Cách 2.** Lưu ý $M = (x + z)(y + t) = xy + zt + xt + yz$. Áp dụng bất đẳng thức $u^2 + v^2 \ge 2uv$ với mọi $u, v$, ta có:
$$\frac{ab}{a + b}(x^2 + y^2) \ge \frac{2ab}{a + b}xy, \qquad (1)$$
$$\frac{ab}{a + b}(z^2 + t^2) \ge \frac{2ab}{a + b}zt, \qquad (2)$$
$$\frac{a^2}{a + b}x^2 + \frac{b^2}{a + b}t^2 \ge \frac{2ab}{a + b}xt, \qquad (3)$$
$$\frac{a^2}{a + b}y^2 + \frac{b^2}{a + b}z^2 \ge \frac{2ab}{a + b}yz. \qquad (4)$$
Cộng từng vế $4$ bất đẳng thức trên ta được:
$$\frac{2ab}{a + b} \cdot M \le a(x^2 + y^2) + b(z^2 + t^2) = 1 \Rightarrow M \le \frac{a + b}{2ab}.$$
Bất đẳng thức trở thành đẳng thức $\iff x = y$, $z = t$, $ax = bt$, $ay = bz$ và $a(x^2 + y^2) + b(z^2 + t^2) = 1$, cho cùng kết quả như cách 1.

**Nhận xét.** Một số bạn lí luận sai khi kết luận $a = b$ (lưu ý $a, b$ đã cho trước), hoặc chỉ nêu hệ điều kiện đẳng thức mà chưa giải chỉ ra nghiệm. Nhiều bạn ở Đồng Nai, TP. Hồ Chí Minh, Thừa Thiên – Huế, Nam Định, Hải Phòng, Quảng Ngãi, Đồng Tháp, Đà Nẵng, Vĩnh Phúc, Hưng Yên, Hải Dương, Khánh Hòa, Nghệ An có lời giải tốt và trọn vẹn.

*LÊ THỐNG NHẤT*

---

## Bài T3/266

*Giả sử các số thực $x, y, z$ đều lớn hơn $-1$ và thỏa mãn $x^3 + y^3 + z^3 \ge x^2 + y^2 + z^2$. Chứng minh rằng $x^5 + y^5 + z^5 \ge x^2 + y^2 + z^2$.*

**Lời giải.** *(của bạn Nguyễn Văn Phúc, 9A, THCS Vĩnh Tường, Vĩnh Phúc)*  
Với $x > -1$ ta có $(x - 1)^2(x + 2) \ge 0$, hay $x^3 - 3x + 2 \ge 0 \iff x^5 - 3x^3 + 2x^2 \ge 0 \iff x^5 \ge 3x^3 - 2x^2 \quad (1)$.  
Lập luận hoàn toàn tương tự với $y > -1$, $z > -1$ ta cũng có:
$$y^5 \ge 3y^3 - 2y^2, \qquad (2)$$
$$z^5 \ge 3z^3 - 2z^2. \qquad (3)$$
Cộng từng vế $(1), (2), (3)$ và kết hợp với giả thiết $x^3 + y^3 + z^3 \ge x^2 + y^2 + z^2$, ta có:
$$x^5 + y^5 + z^5 \ge 3(x^3 + y^3 + z^3) - 2(x^2 + y^2 + z^2) \ge x^2 + y^2 + z^2.$$
Đẳng thức xảy ra khi $x = y = z = 1$.

**Nhận xét.** Các bạn ở Hà Giang, Phú Thọ, Vĩnh Phúc, Hà Nội, Hải Dương, Thái Bình, Nam Định cũng có lời giải tốt.

*TỐ NGUYÊN*

---

## Bài T4/266

*Cho hình thoi $ABCD$ với $\angle A = 120^\circ$. Tia $Ax$ tạo với tia $AB$ góc $BAx$ bằng $15^\circ$ và cắt cạnh $BC$ tại $M$, cắt đường thẳng $CD$ tại $N$. Chứng minh rằng:*
$$\frac{3}{AM^2} + \frac{3}{AN^2} = \frac{4}{AB^2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-14-t4.svg' | relative_url }}" alt="Hình vẽ bài T4/266">
  <figcaption>Hình vẽ bài T4/266</figcaption>
</figure>

**Lời giải.** Trên $DC$ lấy điểm $K$ sao cho $\angle KAN = 90^\circ$, suy ra $\angle DAK = 15^\circ$. Từ đó $\Delta DKA = \Delta BMA$ (g.c.g), suy ra:
$$AK = AM. \qquad (1)$$
Hạ $AH \perp KN$. Xét tam giác vuông $KAN$ có:
$$\frac{1}{AH^2} = \frac{1}{AK^2} + \frac{1}{AN^2}. \qquad (2)$$
Mặt khác, xét $\Delta DAH$ vuông có $\angle D = 60^\circ$ nên $DH = \dfrac{1}{2}AD = \dfrac{1}{2}AB$. Do đó:
$$AH^2 = \frac{3}{4} AB^2. \qquad (3)$$
Từ $(1), (2)$ và $(3)$ ta có $\dfrac{4}{AB^2} = \dfrac{3}{AM^2} + \dfrac{3}{AN^2}$.

**Nhận xét.** Nhược điểm lớn nhất của nhiều lời giải gửi đến là dài dòng (một số bạn dùng lượng giác). Nhiều bạn ở Thái Nguyên, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hải Phòng, Hải Dương, Hưng Yên, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Đắc Lắc, Tây Ninh giải tốt bài này.

*VŨ KIM THỦY*

---

## Bài T5/266

*Cho tam giác $ABC$ vuông cân tại $A$ và $M$ là điểm di động trên đường thẳng $BC$ ($M$ khác $B, C$). Hình chiếu của $M$ lên các đường thẳng $AB$ và $AC$ là $H$ và $K$ tương ứng. Gọi $I$ là giao điểm của các đường thẳng $CH$ và $BK$. Chứng minh rằng các đường thẳng $MI$ luôn đi qua một điểm cố định.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-14-t5.svg' | relative_url }}" alt="Hình vẽ bài T5/266">
  <figcaption>Hình vẽ bài T5/266</figcaption>
</figure>

**Lời giải.** Gọi $D$ là điểm đối xứng của $A$ qua $BC$. Đường thẳng $DI$ cắt $HK$ tại $N$. Gọi $P$ là giao điểm của hai đường thẳng $HM$ và $DC$.

Dễ thấy $\Delta BHD = \Delta AKB$ ($BD = BA$, $\widehat{B} = \widehat{A} = 90^\circ$, $BH = HM = AK$), do đó $\angle BHD = \angle BKA$, suy ra $BK \perp HD$ (tại $E$). Tương tự ta có $CH \perp KD$ (tại $F$). Trong $\Delta DHK$ các đường cao $KE$ và $HF$ gặp nhau tại $I$ nên $DN \perp HK$ $(*)$.

Mặt khác $\Delta PDM = \Delta MHK$ ($DP = BH = HM$, $\widehat{P} = \widehat{M} = 90^\circ$, $MP = MK$), do đó $\angle PMD = \angle MKH$, suy ra $MD \perp HK$ $(**)$. Từ $(*)$ và $(**)$ suy ra $M, I, D$ thẳng hàng, nghĩa là đường thẳng $MI$ luôn đi qua điểm $D$ cố định.

**Nhận xét.** Một số bạn đã phát biểu mở rộng cho tam giác $ABC$ bất kì (liên hệ bài T5/206, THVTT 8/1994) hoặc dùng định lí Mênêlauýt cho tam giác vuông tùy ý. Nhiều bạn ở Quảng Ngãi, Hải Phòng, Phú Thọ, Thái Nguyên, Hưng Yên, Yên Bái, Khánh Hòa, Quảng Bình, Sơn La, Bắc Ninh, Hà Nội, Thanh Hóa, Nghệ An, Nam Định, Hà Nam, Hải Dương, Vĩnh Phúc, Hà Tây, Đắc Lắc có lời giải tương đối gọn và đúng.

*VŨ ĐÌNH HÒA*

---

## Bài T6/266

*Giả sử các góc $\alpha, \beta, \gamma$ thỏa mãn $|\sin\alpha + \sin\beta + \sin\gamma| \ge 2$. Chứng minh rằng $|\cos\alpha + \cos\beta + \cos\gamma| \le \sqrt{5}$.*

**Lời giải.** *(của bạn Nguyễn Văn Tiến, 12A2, Trường PTTH Đức Phổ, Quảng Ngãi)*  
Đặt $x = \sin\alpha$, $y = \sin\beta$, $z = \sin\gamma$. Ta có:
$$x^2 + y^2 + z^2 \ge \frac{1}{3}(x + y + z)^2 \ge \frac{4}{3}.$$
Lại có:
$$(\cos\alpha + \cos\beta + \cos\gamma)^2 \le 3(\cos^2\alpha + \cos^2\beta + \cos^2\gamma) = 3\big[3 - (x^2 + y^2 + z^2)\big] \le 3\left[3 - \frac{4}{3}\right] = 5.$$
Vậy $|\cos\alpha + \cos\beta + \cos\gamma| \le \sqrt{5}$.

**Nhận xét.** Từ cách giải trên, một số bạn (Nguyễn Văn Tiến; Dương Nguyễn Minh Huy, 11/7 PTTH Phan Chu Trinh, Đà Nẵng; Nguyễn Thanh Hải, PTTH Hùng Vương, Việt Trì; Phan Trúc Lâm, 10 PTTH Nghĩa Đàn, Nghệ An) đã tổng quát: nếu $\left|\sum_{i=1}^n \sin\alpha_i\right| \ge a$ thì $\left|\sum_{i=1}^n \cos\alpha_i\right| \le \sqrt{n^2 - a^2}$. Bài toán có rất đông bạn tham gia và tất cả đều giải đúng, ngắn gọn.

*ĐẶNG HÙNG THẮNG*

---

## Bài T7/266

*Tìm mọi cặp số thực $(b, c)$ sao cho với bất kì số thực $a$ thì phương trình $a\cos 2x + b\cos x + c = 0$ có nghiệm thuộc khoảng $\left(0; \dfrac{\pi}{2}\right)$.*

**Lời giải.** Đặt $f(x) = a\cos 2x + b\cos x + c = 2a\cos^2 x + b\cos x + c - a$.

*Điều kiện cần:* Giả sử $(b, c)$ thỏa mãn giả thiết. Nếu $b = 0$, lấy $a = 0$ suy ra $c = 0$.  
Nếu $b \ne 0$, lấy $a = -\dfrac{b}{2\sqrt{2}}$ thì:
$$f(x) = -\frac{b}{\sqrt{2}}\left(\cos x - \frac{1}{\sqrt{2}}\right)^2 + b\left(\frac{1}{\sqrt{2}} + \frac{c}{b}\right) = 0,$$
suy ra $\dfrac{1}{\sqrt{2}} + \dfrac{c}{b} \ge 0$. Lấy $a = -\dfrac{b}{2}$ thì:
$$f(x) = b\left[\cos x(1 - \cos x) + \frac{1}{2} + \frac{c}{b}\right] = 0,$$
suy ra $\dfrac{1}{2} + \dfrac{c}{b} = -\cos x(1 - \cos x) < 0$ với mọi $x \in \left(0; \dfrac{\pi}{2}\right)$.  
Như vậy ta có hoặc $b = c = 0$, hoặc $b \ne 0$ và $-\dfrac{1}{\sqrt{2}} \le \dfrac{c}{b} < -\dfrac{1}{2} \quad (1)$.

*Điều kiện đủ:* Nếu $b = c = 0$ thì $f\left(\dfrac{\pi}{4}\right) = 0$ với mọi $a$. Nếu $b \ne 0$ và $-\dfrac{1}{\sqrt{2}} \le \dfrac{c}{b} < -\dfrac{1}{2}$, ta có:
$$b f\left(\frac{\pi}{4}\right) = b^2\left(\frac{1}{\sqrt{2}} + \frac{c}{b}\right) \ge 0. \qquad (2)$$
Với mọi $x \in \left(0; \dfrac{\pi}{2}\right)$:
$$b\left(f(x) + f\left(\frac{\pi}{2} - x\right)\right) = 2b^2\left(\frac{c}{b} + \frac{1}{2}(\sin x + \cos x)\right)$$
tiến tới $2b^2\left(\dfrac{c}{b} + \dfrac{1}{2}\right) < 0$ khi $x \to 0$, do đó tồn tại $x_0 \in \left(0; \dfrac{\pi}{2}\right)$ mà $b f(x_0) < 0 \quad (3)$.  
Từ $(2)$ và $(3)$, theo định lí Bôxanô – Côsi đối với hàm số liên tục, suy ra tồn tại nghiệm $x \in \left(0; \dfrac{\pi}{2}\right)$ mà $f(x) = 0$.

Vậy các cặp số thực $(b, c)$ thỏa mãn $(1)$ là các cặp số cần tìm.

**Nhận xét.** Tòa soạn nhận được lời giải của $143$ bạn, hầu hết lập luận chưa chặt và chỉ ra $b = c = 0$. Các bạn có lời giải tốt: Hoàng Ngọc Minh (Phú Thọ); Nguyễn Tuấn Thiện, Hoàng Tùng, Trần Tất Đạt (Hà Nội); Phạm Đức Hiệp (Hải Phòng); Vũ Văn Phong (Vĩnh Phúc); Hà Xuân Giáp (Thanh Hóa); Phan Đăng Khoa (Nghệ An); Lâm Hoàng Nguyên (TP. Hồ Chí Minh).

*NGUYỄN MINH ĐỨC*

---

## Bài T8/266

*Giả sử hai số thực $x, y$ thuộc $(0; 1)$ và $x + y = 1$. Tìm giá trị nhỏ nhất của biểu thức $x^x + y^y$.*

**Lời giải.** *(của nhiều bạn)*  
Xét hàm số $f(x) = \ln x - x + 1$, $x \in (0, +\infty)$. Ta có $f'(x) = \dfrac{1}{x} - 1$. Vậy $f'(1) = 0$, $f'(x) > 0$ khi $0 < x < 1$ và $f'(x) < 0$ khi $x > 1$. Suy ra $f(x) \le f(1) = 0 \; \forall x \in (0, +\infty)$.

Do đó với mọi $x, y > 0$ thỏa $x + y = 1$:
$$x f\left(\frac{1}{2x}\right) + y f\left(\frac{1}{2y}\right) \le 0 \iff \ln\left(\frac{1}{2x}\right)^x + \ln\left(\frac{1}{2y}\right)^y \le 0 \Rightarrow x^x \cdot y^y \ge \frac{1}{2}.$$
Mặt khác:
$$x^x + y^y \ge 2\sqrt{x^x \cdot y^y} \ge 2\sqrt{\frac{1}{2}} = \sqrt{2}.$$
Đẳng thức xảy ra khi $x = y = \dfrac{1}{2}$. Vậy giá trị nhỏ nhất của biểu thức $x^x + y^y$ là $\sqrt{2}$.

**Nhận xét.** Tòa soạn nhận được gần $200$ bài giải đúng.

*NGUYỄN VĂN MẬU*

---

## Bài T9/266

*Giả sử $M$ là điểm nằm trong $\Delta ABC$. Gọi $A_1, B_1, C_1$ lần lượt là hình chiếu của $M$ trên các đường thẳng $BC, CA, AB$. Chứng minh rằng:*
$$\frac{MA^2}{(MB_1 + MC_1)^2} + \frac{MB^2}{(MC_1 + MA_1)^2} + \frac{MC^2}{(MA_1 + MB_1)^2} \ge 3.$$
*Đẳng thức xảy ra khi nào?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-14-t9.svg' | relative_url }}" alt="Hình vẽ bài T9/266">
  <figcaption>Hình vẽ bài T9/266</figcaption>
</figure>

**Lời giải.** *(của bạn Nguyễn Khánh, 11A2, PTTH chuyên Yên Bái, Yên Bái)*  
Ta có:
$$\frac{MB_1 + MC_1}{MA} = \frac{MB_1}{MA} + \frac{MC_1}{MA} = \sin\angle MAB_1 + \sin\angle MAC_1 \le 2\sin\frac{\angle MAB_1 + \angle MAC_1}{2} = 2\sin\frac{A}{2}.$$
Suy ra $\dfrac{MA}{MB_1 + MC_1} \ge \dfrac{1}{2\sin\frac{A}{2}}$. Tương tự:
$$\frac{MB}{MC_1 + MA_1} \ge \frac{1}{2\sin\frac{B}{2}}, \qquad \frac{MC}{MA_1 + MB_1} \ge \frac{1}{2\sin\frac{C}{2}}.$$
Vậy:
$$\begin{aligned}
\frac{MA^2}{(MB_1 + MC_1)^2} + \frac{MB^2}{(MC_1 + MA_1)^2} + \frac{MC^2}{(MA_1 + MB_1)^2}
&\ge \frac{1}{4}\left(\frac{1}{\sin^2\frac{A}{2}} + \frac{1}{\sin^2\frac{B}{2}} + \frac{1}{\sin^2\frac{C}{2}}\right) \\
&\ge \frac{3}{4}\sqrt[3]{\frac{1}{\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2}}} \ge \frac{3}{4}\sqrt[3]{\frac{1}{\left(\frac{1}{8}\right)^2}} = 3.
\end{aligned}$$
Đẳng thức xảy ra $\iff \Delta ABC$ đều và $M$ là tâm của tam giác.

**Nhận xét.** Rất nhiều bạn tham gia và đều giải đúng; các bạn Phạm Gia Vĩnh Anh (ĐHSP Hà Nội 1), Trần Tuấn Anh (Nam Định), Ngô Quang Vinh (Bắc Giang), Phạm Ngọc Toàn (Yên Bái) còn đề xuất hướng tổng quát. Nhiều bạn ở Hà Nội, Vinh, TP. Hồ Chí Minh, Khánh Hòa, Hà Giang, Hà Tĩnh có lời giải tốt.

*NGUYỄN MINH HÀ*

---

## Bài T10/266

*Giả sử $n$ ($n \ge 3$) điểm phân biệt $A_i$ ($i = 1, 2, \dots, n$) trong không gian có tính chất: tồn tại điểm $Q$ thỏa mãn các điều kiện:*  
a) *Các hình chiếu $H_i$ của $Q$ lên $A_iA_{i+1}$ đều thuộc đoạn thẳng $A_iA_{i+1}$ với mọi $i$ (coi $A_{n+1}$ trùng với $A_1$);*  
b) *Các tỉ số $\dfrac{H_iA_i}{H_iA_{i+1}} = k$ (không đổi) với mọi $i$.*  
*Chứng minh rằng $n$ điểm $A_1, A_2, \dots, A_n$ cùng nằm trên một mặt cầu.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-14-t10.svg' | relative_url }}" alt="Hình vẽ bài T10/266">
  <figcaption>Hình vẽ bài T10/266</figcaption>
</figure>

**Lời giải 1.** *(của Trần Thị Hà Phương, 12A, PTNK Ngô Sĩ Liên, Bắc Giang và nhiều bạn khác — phương pháp phản chứng)*  
Hiển nhiên các điểm $A_i$ ($i = 1, 2, \dots, n$) cách đều $Q$ khi và chỉ khi $k = 1$. Giả sử $k < 1$. Theo định lí đường vuông góc và đường xiên trong mặt phẳng:
$$H_iA_i < H_iA_{i+1} \iff QA_i < QA_{i+1}.$$
Từ đó dẫn đến dây chuyền bất đẳng thức cùng chiều:
$$QA_1 < QA_2 < \dots < QA_n < QA_{n+1} = QA_1,$$
vô lí! Lập luận tương tự với $k > 1$ cũng dẫn tới mâu thuẫn. Vậy $k = 1$, suy ra $Q$ cách đều tất cả các điểm $A_i$, tức chúng cùng nằm trên ít nhất một mặt cầu tâm $Q$ (duy nhất nếu $A_i$ không đồng phẳng).

**Lời giải 2.** *(Lê Xuân Đại, 12A1, PTTH chuyên Vĩnh Phúc và một số bạn khác)*  
Từ $\dfrac{H_iA_i}{H_iA_{i+1}} = k$ và $H_i \in [A_iA_{i+1}]$ suy ra $H_iA_i = \dfrac{k}{k + 1}A_iA_{i+1}$ và $H_iA_{i+1} = \dfrac{1}{k + 1}A_iA_{i+1}$ ($\forall i$). Theo định lí Pitago:
$$QA_i^2 - QA_{i+1}^2 = H_iA_i^2 - H_iA_{i+1}^2 = \frac{k^2 - 1}{(k + 1)^2}A_iA_{i+1}^2 = \frac{k - 1}{k + 1}A_iA_{i+1}^2 \quad (\forall i).$$
Cộng từng vế $n$ đẳng thức trên (thay $A_{n+1}$ bởi $A_1$):
$$\frac{k - 1}{k + 1}\sum_{i=1}^n A_iA_{i+1}^2 = \sum_{i=1}^n QA_i^2 - \sum_{i=1}^n QA_{i+1}^2 = 0.$$
Vì các điểm $A_i$ phân biệt nên $\sum_{i=1}^n A_iA_{i+1}^2 > 0$, do đó $k - 1 = 0$, hay $k = 1$ (đpcm).

**Nhận xét.** Lời giải 1 vừa ngắn gọn vừa không cần dùng điều kiện a) (nhiều bạn như Trần Thị Hà Phương, Trần Tất Đạt, Nguyễn Hoàng Thạch, Nguyễn Dư Thái, Phạm Hồng Quân, Lê Viết Quốc đã chỉ ra điều kiện a) là thừa). Một số bạn làm theo cách 2 nhưng quên chứng minh tổng $\sum H_iA_{i+1}^2 > 0$ (chỉ có bạn Ngô Quốc Anh chú ý). Nhiều bạn ở Hà Nội, Bắc Ninh, Hà Tây, Vĩnh Phúc, Hải Dương, Hưng Yên, Hải Phòng, Hà Nam, Nam Định, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Khánh Hòa có lời giải tốt.

*NGUYỄN ĐĂNG PHÁT*

---

## Bài L1/266

*Một vật trượt không vận tốc ban đầu từ đỉnh của một mặt phẳng nghiêng với góc nghiêng $\alpha$. Hệ số ma sát $\mu$ giữa vật và mặt phẳng nghiêng tăng tỉ lệ với khoảng cách $x$ từ đỉnh tới chân mặt phẳng nghiêng: $\mu = bx$. Vật dừng lại trước khi đến chân mặt phẳng nghiêng. Hãy tìm thời gian $t$ kể từ lúc vật bắt đầu chuyển động cho đến lúc dừng lại.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-14-l1.svg' | relative_url }}" alt="Hình vẽ bài L1/266: Vật trượt trên mặt phẳng nghiêng">
  <figcaption>Hình vẽ bài L1/266</figcaption>
</figure>

**Hướng dẫn giải.** Chọn gốc tọa độ $O$ của trục $Ox$ tại đỉnh $A$ của mặt phẳng nghiêng. Áp dụng định luật II Niutơn: $\vec{P} + \vec{N} + \vec{F}_{ms} = m\vec{a}$. Chiếu lên các trục $Ox$ và $Oy$ ta được:
$$mg\sin\alpha - F_{ms} = ma \quad (1), \qquad mg\cos\alpha - N = 0 \quad (2), \qquad F_{ms} = \mu N \quad (3).$$
Từ $(1), (2), (3)$ suy ra:
$$mx'' = mg\sin\alpha - bx \cdot mg\cos\alpha \iff x'' = -bg\cos\alpha\left(x - \frac{\tan\alpha}{b}\right).$$
Đặt $x_0 = \dfrac{\tan\alpha}{b}$ và đổi biến $X = x - x_0$ (dời gốc tọa độ đến vị trí cân bằng $x = x_0$ nơi hợp lực bằng $0$), ta được:
$$X'' + \omega^2 X = 0 \quad \text{với } \omega^2 = bg\cos\alpha.$$
Phương trình có nghiệm $X = A\sin(\omega t + \varphi)$, hay $x = A\sin(\omega t + \varphi) + x_0$. Khi đi từ đỉnh $A$ đến điểm dừng $B$, chuyển động của vật giống như nửa chu kì dao động điều hòa của con lắc với chu kì $T = \dfrac{2\pi}{\omega} = \dfrac{2\pi}{\sqrt{bg\cos\alpha}}$.  
Do đó thời gian vật chuyển động từ $A$ đến $B$ là:
$$t = \frac{T}{2} = \frac{\pi}{\sqrt{bg\cos\alpha}}.$$
*(Lưu ý: khi đến $B$, vật dừng hẳn chứ không dao động ngược trở lại.)*

**Nhận xét.** Các bạn ở Hải Phòng, Đà Nẵng, Hà Nội, Ninh Bình, Thừa Thiên – Huế, Hà Tĩnh, TP. Hồ Chí Minh, Quảng Ngãi, Vĩnh Phúc có lập luận chính xác và đầy đủ.

*MAI ANH*

---

## Bài L2/266

*Cho mạch điện xoay chiều có sơ đồ như hình vẽ dưới. Hiệu điện thế xoay chiều giữa hai đầu $A, B$ là $u_{AB} = 80\sqrt{2}\sin 100\pi t\;\text{(V)}$; $R$ là biến trở.*  
1) *Khi $R = R_1$ thì $u_{MB} = 60\sqrt{2}\sin\left(100\pi t + \dfrac{\pi}{2}\right)\;\text{(V)}$; $i = \sqrt{2}\sin\left(100\pi t + \dfrac{\pi}{6}\right)\;\text{(A)}$. Viết biểu thức $u_{AM}$ và tính các giá trị $R_1, L, r, C$.*  
2) *Khi $R = R_2$ thì công suất trên biến trở $R$ có giá trị cực đại. Tìm $R_2$ và giá trị cực đại của công suất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-14-l2-circuit.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/266">
  <figcaption>Sơ đồ mạch điện bài L2/266</figcaption>
</figure>

**Hướng dẫn giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-14-l2-phasor.svg' | relative_url }}" alt="Giản đồ vectơ bài L2/266">
  <figcaption>Giản đồ vectơ bài L2/266</figcaption>
</figure>

1) Áp dụng phương pháp giản đồ vectơ: $\vec{I}$ sớm pha hơn $\vec{U}_{AB}$ góc $\dfrac{\pi}{6}$, $\vec{U}_{MB} = \vec{U}_r + \vec{U}_L$ và $\vec{U}_{MB} \perp \vec{U}_{AB}$. Từ giản đồ tìm được $U_{AM}$ và độ lệch pha $\alpha$ giữa $\vec{U}_{AM}$ và $\vec{U}_{AB}$:
$$U_{AM} = \sqrt{U_{AB}^2 + U_{MB}^2} = 100\,\text{V}, \qquad \tan\alpha = \frac{U_{MB}}{U_{AB}} = \frac{3}{4} \Rightarrow \alpha = \arctan\frac{3}{4} \approx 0{,}643\,\text{rad}.$$
Do đó:
$$u_{AM} \approx 100\sqrt{2}\sin(100\pi t - 0{,}643)\;\text{(V)}.$$
Từ hình vẽ ta lại có:
$$U_r = U_{MB}\sin\frac{\pi}{6} = 30\,\text{V} = rI, \qquad U_L = U_{MB}\cos\frac{\pi}{6} = 30\sqrt{3}\,\text{V} = Z_L I.$$
Vì $I = 1\,\text{A}$, suy ra $r = 30\,\Omega$ và $L = \dfrac{0{,}3\sqrt{3}}{\pi} \approx 0{,}165\,\text{H}$.

Ngoài ra, $\cos\dfrac{\pi}{6} = \dfrac{R_1 + r}{Z}$ với $Z = \dfrac{U_{AB}}{I} = 80\,\Omega$, suy ra $R_1 + r = 40\sqrt{3} \Rightarrow R_1 \approx 39{,}3\,\Omega$.  
Ta có $\tan\left(-\dfrac{\pi}{6}\right) = \dfrac{Z_L - Z_C}{R_1 + r} \Rightarrow Z_C \approx 92\,\Omega$ và $C = \dfrac{1}{9200\pi}\,\text{F} \approx 34{,}6\,\mu\text{F}$.

2) Công suất tỏa nhiệt trên biến trở $R$:
$$P_R = I^2 R = \frac{U^2 R}{(R + r)^2 + (Z_L - Z_C)^2} = \frac{U^2}{R + \dfrac{r^2 + (Z_L - Z_C)^2}{R} + 2r}.$$
$P_R$ đạt cực đại khi mẫu số nhỏ nhất, tức là khi
$$R = R_2 = \sqrt{r^2 + (Z_L - Z_C)^2} = 50\,\Omega;$$
khi đó $P_{\max} = 40\,\text{W}$.

**Nhận xét.** Các bạn ở Phú Yên, Quảng Bình, Bắc Ninh, Hải Phòng, Hải Dương, Đà Nẵng, Quảng Ninh, Phú Thọ, Vĩnh Phúc, Nghệ An có lời giải hoàn chỉnh và gọn, không sai sót.

*MAI ANH*
