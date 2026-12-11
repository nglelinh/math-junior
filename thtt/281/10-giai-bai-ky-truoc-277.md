---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 277)"
slug: "10-giai-bai-ky-truoc-277"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 281
month: "11"
year: 2000
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/281/10-giai-bai-ky-truoc-277/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/277

*Tìm tất cả các bộ số nguyên $(a, b, c, d)$ thỏa mãn đồng thời các điều kiện:*
$$\begin{cases} a^3 + 3b = c^3 & (1) \\ b^3 + 3a = d^3 & (2) \end{cases}$$

**Lời giải** *(dựa theo Vũ Quốc Mỹ, 9H THCS Trưng Vương, Hà Nội)*. Ta xét $3$ trường hợp:

1. Nếu $a = 0$ thì $3b = c^3$ và $b = d$ suy ra nghiệm $(a, b, c, d)$ có dạng $(0, 9k^3, 3k, 9k^3)$ với $k \in \mathbb{Z}$.
2. Nếu $b = 0$ thì $a = c$ và $3a = d^3$ suy ra nghiệm $(a, b, c, d)$ có dạng $(9k^3, 0, 9k^3, 3k)$ với $k \in \mathbb{Z}$.
3. Nếu $a \ne 0$ và $b \ne 0$. Xét trường hợp $a \le b$:
   - a) Với $0 < a \le b$ thì $b^3 < b^3 + 3a = d^3 < b^3 + 3b^2 + 3b + 1 = (b + 1)^3 \implies$ không tồn tại số nguyên $d$ như vậy.
   - b) Với $a \le b < 0$ thì $a^3 > a^3 + 3b = c^3 > a^3 - 3a^2 + 3a - 1 = (a - 1)^3 \implies$ không tồn tại số nguyên $c$ như vậy.
   - c) Với $a < 0 < b$ thì $b \ge a + 2$. Từ $3(b - 1)^2 + 4 > 0$ suy ra $3b^2 - 3b + 1 > 3b - 6 \ge 3a$ nên:
     $$(b - 1)^3 = b^3 - 3b^2 + 3b - 1 < b^3 + 3a = d^3 < b^3 \implies \text{không tồn tại số nguyên } d \text{ như vậy.}$$

Lập luận tương tự với trường hợp $a > b$ cũng suy ra vô nghiệm. Vậy chỉ có các bộ số $(0, 9k^3, 3k, 9k^3)$ và $(9k^3, 0, 9k^3, 3k)$ với $k \in \mathbb{Z}$ thỏa mãn đề bài.

**Nhận xét.** Một số bạn không sử dụng tính chất của số nguyên $a < b \implies a + 1 \le b$ mà xét tính chia hết nên biện luận dài dòng. Các bạn có lời giải đúng và gọn: Nguyễn Đức Tâm (Hà Nội), Trần Thanh Hải, Hoàng Ngọc Minh (Phú Thọ), Nguyễn Tiến Cường (Hà Tây).

*TỐ NGUYÊN*

---

## Bài T2/277

*Tìm giá trị lớn nhất của biểu thức $20xy + 11xz + 2000yz$, trong đó các số tự nhiên $x, y, z$ thỏa mãn $x + y + z = 2000$.*

**Lời giải.** Bạn Phạm Thành Trung, 9A, THPT Nguyễn Trãi, Tp Hải Dương đã giải bài toán cho trường hợp tổng quát thay thế $20, 11$ và $2000$ bởi các hệ số $m, n, p$ thỏa mãn $0 < m, n < m + n \le p$ và $S = x + y + z \ge 0$ với $S$ chẵn.

Áp dụng bất đẳng thức $ab \le \dfrac{(a + b)^2}{4}$ và chú ý rằng $S - (x + y) \le S - y$ ta có:
$$\begin{aligned}
mxy + nxz + pyz &= (mxy + myz) + (nxz + nyz) + (p - m - n)yz \\
&\le my(x + z) + nz(x + y) + (p - m - n)y(S - y) \\
&= my(S - y) + nz(S - z) + (p - m - n)\frac{S^2}{4} \\
&\le m\frac{S^2}{4} + n\frac{S^2}{4} + (p - m - n)\frac{S^2}{4} = p\frac{S^2}{4}.
\end{aligned}$$
Đẳng thức chỉ xảy ra khi $x = 0$, $y = z = \dfrac{S}{2}$.

**Nhận xét.** Có bạn cũng tổng quát bài toán cho hệ số dương tùy ý, nhưng nếu thiếu điều kiện ràng buộc $m + n \le p$ thì nghiệm bài toán không đúng như các bạn đưa ra. Các bạn có lời giải ngắn gọn hơn cả: Phạm Thành Trung, Nguyễn Thành Nam (Hải Dương); Kim Đình Trường (Vĩnh Phúc); Nguyễn Thành Nhân (Bạc Liêu); Nguyễn Anh Tôn (Hà Nội).

*VŨ ĐÌNH HÒA*

---

## Bài T3/277

*Giải phương trình:*
$$\sqrt[5]{27}x^{10} - 5x^6 + \sqrt[5]{864} = 0.$$

**Lời giải.** Ta thấy $x = 0$ không thỏa mãn phương trình nên chia hai vế cho $x^6$ sẽ được phương trình tương đương:
$$\sqrt[5]{27}x^4 + \frac{\sqrt[5]{32 \cdot 27}}{x^6} = 5 \iff x^4 + \frac{2}{x^6} = 5\sqrt[5]{\frac{1}{27}}.$$
Áp dụng bất đẳng thức Côsi cho $5$ số dương ta có:
$$x^4 + \frac{2}{x^6} = \frac{x^4}{3} + \frac{x^4}{3} + \frac{x^4}{3} + \frac{1}{x^6} + \frac{1}{x^6} \ge 5\sqrt[5]{\frac{1}{27}}.$$
Do đó: $x$ thỏa mãn phương trình $\iff$ bất đẳng thức trên trở thành đẳng thức $\iff \dfrac{x^4}{3} = \dfrac{1}{x^6} \iff x^{10} = 3 \iff x = \pm \sqrt[10]{3}$.

**Nhận xét.**
1. Một số bạn THPT cũng tham gia giải bằng cách đặt $t = x^2$ và đưa về xét hàm số $y = t^5 - \dfrac{5}{\sqrt[5]{27}} t^3 + 2$ với $t \ge 0$ sẽ thấy $f(t) = 0 \iff t = \sqrt[10]{9} \iff x = \pm \sqrt[10]{3}$.
2. Nhiều bạn dùng bất đẳng thức Côsi theo hướng khác, chẳng hạn áp dụng cho $5$ số $\dfrac{x^{10}}{3}, \dfrac{x^{10}}{3}, \dfrac{x^{10}}{3}, 1, 1$ vẫn ra kết quả đúng.
3. Một số bạn đưa phương trình về dạng tích:
$$(x^2 - \sqrt[5]{3})^2(\sqrt[5]{27}x^6 + 2\sqrt[5]{81}x^4 + 4x^2 + 2\sqrt[5]{3}) = 0$$
và tìm được nghiệm đúng.
4. Nhiều bạn học sinh THCS trên cả nước (Phú Thọ, Hòa Bình, Khánh Hòa, Đồng Nai, Nghệ An, Hà Tĩnh, Bạc Liêu, Vĩnh Phúc, Quảng Ngãi, Hưng Yên, Đắk Lắk, Nam Định, Hà Tây, Tp Hồ Chí Minh, Đồng Tháp, Bắc Giang, Hà Nội, Hải Phòng, Hải Dương) có lời giải tốt và trình bày mạch lạc.

*LÊ THỐNG NHẤT*

---

## Bài T4/277

*Gọi $G$ là trọng tâm và $I$ là tâm đường tròn nội tiếp $\triangle ABC$. Chứng minh rằng nếu $\operatorname{tg}\dfrac{B}{2} \cdot \operatorname{tg}\dfrac{C}{2} = \dfrac{1}{3}$ thì $IG$ song song với $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/figures/fig-t4-277.svg' | relative_url }}" alt="Hình vẽ Bài T4/277">
</figure>

**Lời giải.** Đặt $BC = a$, $CA = b$, $AB = c$ và $2p = a + b + c$, $IK = r$, $AH = h$ như trên hình vẽ. Dễ thấy $BK = p - b$, $CK = p - c$. Ta có:
$$\operatorname{tg}\frac{B}{2} \cdot \operatorname{tg}\frac{C}{2} = \frac{IK}{BK} \cdot \frac{IK}{CK} = \frac{r^2}{(p - b)(p - c)} = \frac{r^2 p(p - a)}{p(p - a)(p - b)(p - c)} = \frac{Sr(p - a)}{S^2} = \frac{rp - ra}{S} = 1 - \frac{2r}{h} \qquad (1).$$
Từ đó:
$$\operatorname{tg}\frac{B}{2} \cdot \operatorname{tg}\frac{C}{2} = \frac{1}{3} \iff 1 - \frac{2r}{h} = \frac{1}{3} \iff \frac{r}{h} = \frac{1}{3} \iff \frac{r}{h} = \frac{GM}{AM} \iff \frac{r}{h} = \frac{GE}{h} \iff IK = GE.$$
Như vậy nếu $2$ điểm $G, I$ phân biệt thì $IG \parallel BC \iff \operatorname{tg}\dfrac{B}{2} \cdot \operatorname{tg}\dfrac{C}{2} = \dfrac{1}{3}$.

**Nhận xét.** Một số bạn có nhận xét là phần đảo cũng đúng. Đông đảo bạn đọc từ Hà Nội, Thái Nguyên, Phú Thọ, Vĩnh Phúc, Hà Tây, Hòa Bình, Bắc Giang, Thái Bình, Hưng Yên, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Phú Yên, Khánh Hòa, Đồng Nai, Tp Hồ Chí Minh, Bạc Liêu có lời giải tốt.

*VIỆT HẢI*

---

## Bài T5/277

*Cho tam giác $ABC$. Đường tròn tâm $O$ nội tiếp $\triangle ABC$ tiếp xúc với các cạnh $AB, AC, BC$ lần lượt tại $D, E, F$. Đường tròn tâm $Q$ bàng tiếp $\triangle ABC$ tiếp xúc với các cạnh $BC$, tia $AB$, tia $AC$ theo thứ tự tại $K, H, I$. Đường thẳng $DE$ cắt các tia $BO$ và $CO$ lần lượt tại $M$ và $N$. Đường thẳng $HI$ cắt các tia $BQ$ và $CQ$ lần lượt tại $R$ và $S$. Chứng minh rằng:*
- a) $\triangle FMN = \triangle KRS$.
- b) $\dfrac{IS}{AB} = \dfrac{SR}{BC} = \dfrac{RH}{CA}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/figures/fig-t5-277.svg' | relative_url }}" alt="Hình vẽ Bài T5/277">
</figure>

**Lời giải.**
**a)** Xét trường hợp $M$ nằm ngoài và $N$ nằm trong tam giác $ABC$. Các trường hợp còn lại xét tương tự.

Ta có $\widehat{MEC} = \widehat{AEN} = \dfrac{180^\circ - \widehat{A}}{2} = \widehat{OBC} + \widehat{OCB} = \widehat{MOC}$ nên $MCOE$ là tứ giác nội tiếp. Suy ra:
$$\widehat{OEC} = 90^\circ = \widehat{BMC} \qquad (1)$$
Tương tự tứ giác $CRQI$ nội tiếp suy ra:
$$\widehat{CRQ} = \widehat{CIQ} = 90^\circ \qquad (2)$$
Mặt khác:
$$\widehat{MBQ} = 90^\circ \qquad (3)$$
Từ (1), (2), (3) ta có $MBRC$ là hình chữ nhật.

Gọi $T$ là trung điểm $BC$. Ta có $M$ và $R$ đối xứng nhau qua $T$. Tương tự $N, S$ đối xứng nhau qua $T$. Từ tính chất tiếp tuyến ta suy ra $BF = CK$. Từ đó có $TF = TK$ hay $F$ và $K$ đối xứng nhau qua $T$. Vậy $\triangle FMN = \triangle KRS$.

**b)** Ta có $\widehat{BKR} = \widehat{BHR} = \widehat{AHI} = \widehat{AIH} = \widehat{CIS}$. Nên tứ giác $RKCI$ là nội tiếp. Do đó $\widehat{KRS} = \widehat{ACB}$.

Tương tự $\widehat{KSR} = \widehat{ABC}$. Vậy $\triangle KRS \sim \triangle ACB$. Suy ra:
$$\frac{KS}{AB} = \frac{SR}{BC} = \frac{KR}{AC}.$$
Mà $KS = SI$ và $KR = HR$ nên $\dfrac{IS}{AB} = \dfrac{SR}{BC} = \dfrac{RH}{CA}$.

**Nhận xét.** Các bạn giải tốt bài này: Trần Bình Minh (Yên Bái), Trần Thanh Hải (Phú Thọ), Kim Đình Trường, Nguyễn Tuấn Học (Vĩnh Phúc), Nguyễn Thành Nam, Phạm Thành Trung (Hải Dương), Phạm Anh Minh (Hải Phòng), Đỗ Thị Hải Yến, Ngô Huy Hoàng (Nam Định), Hoàng Thị Hằng (Thanh Hóa), Phan Công Mạnh (Nghệ An), Đặng Đình Thuận (Quảng Ngãi), Nguyễn Đình Khuông (Tp Hồ Chí Minh), Nguyễn Tiến Dũng (Bến Tre).

*VŨ KIM THỦY*

---

## Bài T6/277

*Chứng minh rằng số $2000^{2^{2000}}$ là tổng của hai số chính phương.*

**Lời giải** *(của bạn Trần Việt Hưng, 9H, THCS Trưng Vương, Hà Nội)*. Ta có nhận xét: *Nếu $n$ là tổng của hai số chính phương thì $n^2$ cũng là tổng hai số chính phương.*

Thật vậy, giả sử $a^2 + b^2 = n \implies n^2 = (a^2 + b^2)^2 = (a^2 - b^2)^2 + (2ab)^2$.

Lại có $2000 = 40^2 + 20^2$ do đó áp dụng bổ đề thì $2000^2, \dots, 2000^{2^n}$ là tổng của hai số chính phương với mọi $n \in \mathbb{N}^*$.

**Nhận xét.** Bài này được nhiều bạn tham gia giải (các bạn có lời giải tốt từ Vĩnh Phúc, Hà Nội, Hải Dương, Thanh Hóa, Tiền Giang, Quy Nhơn). Một cách tổng quát có thể chứng minh được rằng: *số nguyên dương $n$ là tổng của hai số chính phương khi và chỉ khi trong phân tích nguyên tố của $n$ các ước nguyên tố dạng $4k + 3$ phải có số mũ chẵn* (xem chứng minh trong cuốn *Bài giảng số học*, NXB Giáo dục 1996).

*ĐẶNG HÙNG THẮNG*

---

## Bài T7/277

*Tìm tất cả các số hữu tỉ $p, r, s$ thỏa mãn:*
$$p\cos\frac{\pi}{7} + r\cos\frac{2\pi}{7} + s\cos\frac{3\pi}{7} = 1.$$

**Lời giải** *(của đa số các bạn)*. Ta có $\sin\dfrac{4\pi}{7} = \sin\dfrac{3\pi}{7}$. Hay:
$$4\cos\frac{2\pi}{7}\cos\frac{\pi}{7}\sin\frac{\pi}{7} = 3\sin\frac{\pi}{7} - 4\sin^3\frac{\pi}{7}.$$
Suy ra:
$$8\cos^3\frac{\pi}{7} - 4\cos^2\frac{\pi}{7} - 4\cos\frac{\pi}{7} + 1 = 0 \qquad (1)$$
Suy ra $x = \cos\dfrac{\pi}{7}$ là một nghiệm của đa thức $P(x) = 8x^3 - 4x^2 - 4x + 1$. Mặt khác các số $\pm 1, \pm\dfrac{1}{2}, \pm\dfrac{1}{4}, \pm\dfrac{1}{8}$ không là nghiệm của $P(x)$ nên $P(x)$ không có nghiệm hữu tỉ. Điều đó chứng tỏ rằng $\cos\dfrac{\pi}{7}$ là một số vô tỉ.

Ta chứng minh rằng không tồn tại đa thức bậc nhỏ hơn $3$ với các hệ số hữu tỉ nhận $x = \cos\dfrac{\pi}{7}$ là nghiệm. Giả sử $Q(x)$ là đa thức bậc nhỏ hơn $3$ với các hệ số hữu tỉ nhận $x = \cos\dfrac{\pi}{7}$ là nghiệm. Chia $P(x)$ cho $Q(x)$ ta được $P(x) = Q(x)h(x) + R(x)$ với $\deg h(x) = 1$ (hệ số của $h(x)$ là các số hữu tỉ) và $R(x) = c\ (\forall x)$ hoặc $\deg R(x) = 1$.

- Nếu $\deg h(x) = 1$ và $R(x) = c\ (\forall x)$ thì $P\left(\cos\dfrac{\pi}{7}\right) = Q\left(\cos\dfrac{\pi}{7}\right)h\left(\cos\dfrac{\pi}{7}\right) + R\left(\cos\dfrac{\pi}{7}\right) \implies c = 0$. Suy ra $P(x)$ có nghiệm hữu tỉ, điều này không xảy ra.
- Nếu $\deg R(x) = 1$ thì $P\left(\cos\dfrac{\pi}{7}\right) = Q\left(\cos\dfrac{\pi}{7}\right)h\left(\cos\dfrac{\pi}{7}\right) + R\left(\cos\dfrac{\pi}{7}\right) \implies R\left(\cos\dfrac{\pi}{7}\right) = 0$, điều này không xảy ra vì $\cos\dfrac{\pi}{7}$ là số vô tỉ.

Theo bài ra thì tồn tại các số hữu tỉ $p, r, s$ thỏa mãn:
$$p\cos\frac{\pi}{7} + r\cos\frac{2\pi}{7} + s\cos\frac{3\pi}{7} = 1.$$
Suy ra:
$$p\cos\frac{\pi}{7} + r\left(2\cos^2\frac{\pi}{7} - 1\right) + s\left(4\cos^3\frac{\pi}{7} - 3\cos\frac{\pi}{7}\right) = 1.$$
Sử dụng (1) ta được:
$$(2r + 2s)\cos^2\frac{\pi}{7} + (p - s)\cos\frac{\pi}{7} - r - \frac{s}{2} - 1 = 0.$$
Suy ra $\cos\dfrac{\pi}{7}$ là nghiệm của một đa thức với hệ số hữu tỉ và với bậc nhỏ hơn $3$. Vậy đa thức đó phải đồng nhất bằng $0$. Do đó:
$$\begin{cases} 2r + 2s = 0 \\ p - s = 0 \\ -r - \dfrac{s}{2} - 1 = 0. \end{cases}$$
Hay $(p, r, s) = (2, -2, 2)$. Thử lại ta thấy các giá trị $p, r, s$ như trên thỏa mãn.

**Nhận xét.** Đa số các bạn đều xác định đúng đáp số, nhưng nhiều chứng minh không được chính xác, không chặt chẽ. Nhiều bạn học sinh từ Yên Bái, Quảng Ngãi, Tiền Giang, Quảng Trị, Thái Nguyên, Nam Định, Quảng Bình, Nghệ An, Đà Nẵng, Thừa Thiên – Huế, Gia Lai, Hải Dương, Vĩnh Phúc, Phú Thọ, Tp Hồ Chí Minh, Hà Nội, Thanh Hóa, Hải Phòng, Đồng Tháp, Bạc Liêu, Bà Rịa – Vũng Tàu giải tốt.

*NGUYỄN VĂN MẬU*

---

## Bài T8/277

*Cho số thực $x$ sao cho $0 < x < \pi$ và $\dfrac{x}{\pi}$ không là số hữu tỉ. Đặt $S_1 = \sin x$, $S_2 = \sin x + \sin 2x$, ..., $S_n = \sin x + \sin 2x + \dots + \sin nx$. Gọi $t_n$ là số các hạng âm trong dãy $S_1, S_2, \dots, S_n$. Chứng minh rằng:*
$$\lim_{n \to +\infty} \frac{t_n}{n} = \frac{x}{2\pi}.$$

**Lời giải** *(của bạn Hoàng Ngọc Minh, 9C, THCS Việt Trì, Phú Thọ và nhiều bạn)*. Trước hết chú ý:
$$S_m = \frac{\displaystyle\sum_{i=1}^m \left(\cos\left(i - \frac{1}{2}\right)x - \cos\left(i + \frac{1}{2}\right)x\right)}{2\sin\dfrac{x}{2}} = \frac{\cos\dfrac{x}{2} - \cos\left(m + \dfrac{1}{2}\right)x}{2\sin\dfrac{x}{2}} = \frac{\sin\dfrac{mx}{2}\sin\dfrac{(m + 1)x}{2}}{\sin\dfrac{x}{2}}.$$
Do $0 < x < \pi$ và $\dfrac{x}{\pi}$ là số vô tỉ nên $S_m < 0 \iff$ tồn tại $l \in \mathbb{N}^*$ thỏa mãn $\dfrac{mx}{2} < l\pi < \dfrac{(m + 1)x}{2}$; với mỗi số $m$, số $l$ như trên nếu tồn tại thì duy nhất. Bởi vậy $t_n$ bằng số các số $l \in \mathbb{N}^*$ mà $l\pi < \dfrac{(n + 1)x}{2}$, tức là $t_n = \left[\dfrac{(n + 1)x}{2\pi}\right]$.

Hệ quả là:
$$\frac{1}{n}\left(\frac{(n + 1)x}{2\pi} - 1\right) < \frac{t_n}{n} < \frac{(n + 1)x}{n \cdot 2\pi}.$$
Chú ý:
$$\lim_{n \to +\infty} \frac{1}{n}\left(\frac{(n + 1)x}{2\pi} - 1\right) = \lim_{n \to +\infty} \frac{(n + 1)x}{n \cdot 2\pi} = \frac{x}{2\pi}.$$
Theo định lí kẹp trong lí thuyết giới hạn dãy số ta có:
$$\lim_{n \to +\infty} \frac{t_n}{n} = \frac{x}{2\pi} \quad \text{(đpcm)}.$$

**Nhận xét.**
1. Đây không phải là bài toán dạng mới, ví dụ bài toán cùng dạng là bài T4 – THTT số 4, năm 1985 (là bài 202 trong sách *Dãy số* của Phan Huy Khải). Có 66 bạn gửi lời giải tới Tòa soạn và tất cả các bạn giải đúng theo ý như trên.
2. Nhiều bạn học sinh lớp 10 từ Phú Thọ, Vĩnh Phúc, Hải Dương, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Trị, Quảng Ngãi, Bà Rịa – Vũng Tàu có lời giải tốt.

*NGUYỄN MINH ĐỨC*

---

## Bài T9/277

*Cho tứ giác $ABCD$ vừa nội tiếp một đường tròn tâm $O$ vừa ngoại tiếp một đường tròn tâm $I$. Đường thẳng qua $I$ song song với một cạnh của tứ giác, cắt hai cạnh đối diện còn lại ở hai điểm $M$ và $N$. Chứng minh rằng độ dài $MN$ không phụ thuộc vào việc chọn cạnh để kẻ đường thẳng song song với nó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/figures/fig-t9-277.svg' | relative_url }}" alt="Hình vẽ Bài T9/277">
</figure>

**Lời giải. Cách 1** *(của nhiều bạn)*. Kí hiệu độ lớn các góc của tứ giác $ABCD$ như sau: $\widehat{A} = \alpha$, $\widehat{B} = \beta$, $\widehat{C} = \gamma$, $\widehat{D} = \delta$, trong đó $\alpha + \gamma = \beta + \delta = \pi$ (vì $ABCD$ là tứ giác nội tiếp).

Qua $I$ dựng đoạn thẳng $MN \parallel AB$, $M \in AD$, $N \in BC$. Giả sử đường tròn $(I)$ tiếp xúc với $AD$ ở $P$ và với $BC$ ở $Q$. Xét hai tam giác $IMP$ và $INQ$ vuông ở $P$ và $Q$, ta có $\widehat{IMP} = \gamma$, $\widehat{NIQ} = \delta$ nếu $\alpha$ và $\beta$ đều lớn hơn $\dfrac{\pi}{2}$ (như trường hợp hình vẽ trên), hoặc $\widehat{IMP} = \alpha$, $\widehat{INQ} = \beta$ nếu $\alpha < \dfrac{\pi}{2}$, $\beta < \dfrac{\pi}{2}$. Từ hai tam giác vuông nói trên, ta được: $IP = IQ = r$,
$$MN = MI + IN = r\left(\frac{1}{\sin\gamma} + \frac{1}{\sin\delta}\right) \quad \text{hoặc} \quad MN = r\left(\frac{1}{\sin\alpha} + \frac{1}{\sin\beta}\right),$$
trong đó $r$ là bán kính đường tròn $(I)$ nội tiếp tứ giác $ABCD$.

Lại vì $ABCD$ nội tiếp một đường tròn bán kính $R$ nên ta có:
$$\sin\gamma = \sin\alpha = \frac{BD}{2R}, \qquad \sin\delta = \sin\beta = \frac{AC}{2R}.$$
Thay vào các đẳng thức trên, ta được:
$$MN = 2Rr \cdot \frac{AC + BD}{AC \cdot BD} \qquad (1)$$
hoặc:
$$MN = \frac{r}{2}\left(\frac{1}{\sin\alpha} + \frac{1}{\sin\beta} + \frac{1}{\sin\gamma} + \frac{1}{\sin\delta}\right) \qquad (2)$$
Một trong hai hệ thức (1) và (2) chứng tỏ rằng độ dài đoạn thẳng $MN$ không phụ thuộc vào việc chọn cạnh để kẻ đường thẳng song song với nó.

**Cách 2** *(Dựa theo Trần Bình Minh, 9K, THCS Lê Hồng Phong, Tx. Yên Bái; Nguyễn Hoàng Thạch, 11T, THPT Hà Nội – Amsterdam, Hà Nội)*.

Kẻ thêm tiếp tuyến thứ hai của đường tròn $(I)$, song song với tiếp tuyến sẵn có $AB$, cắt các đường thẳng $AD$ và $BC$ theo thứ tự ở $E$ và $F$, thế thì $MN$ là đường trung bình của hình thang $ABFE$:
$$2MN = AB + EF \qquad (3)$$
Gọi $G$ là giao điểm của $CD$ và $EF$, dễ thấy rằng $\widehat{GCF} = \widehat{GED} (= \alpha)$, cũng vậy, $\widehat{GFC} = \widehat{GDE} (= \beta)$ và do đó, $\triangle GCF \sim \triangle GED$. Mặt khác đường tròn $(I)$ lại là đường tròn bàng tiếp chung của hai tam giác $GCF$ và $GED$ ứng với hai góc tương ứng bằng nhau của chúng là $\widehat{GCF}$ và $\widehat{GED}$ (vì $\widehat{DCB} = \widehat{FEA} = \gamma$). Bởi vậy, các đoạn tiếp tuyến của $(I)$ kẻ từ $C$ và $E$ đến $(I)$ phải bằng nhau: $CQ = CQ' = EP = EP'$ (bằng nửa chu vi của hai tam giác $GCF$ và $GED$). Suy ra, hai tam giác đồng dạng có chu vi bằng nhau thì bằng nhau, và do đó: $CG = EG$, $GF = GD$. Từ đó ta được:
$$CG + GD = EG + GF, \quad \text{nghĩa là: } CD = EF \qquad (4)$$
Từ (3) và (4), ta được:
$$2MN = AB + CD \qquad (5)$$
Lại vì tứ giác (lồi) $ABCD$ ngoại tiếp đường tròn $(I)$ nên ta có:
$$AB + CD = BC + DA \qquad (6)$$
Cuối cùng, từ (5) và (6) ta được:
$$MN = \frac{1}{4}(AB + BC + CD + DA) \qquad (7)$$
Hệ thức (7) chứng tỏ rằng độ dài đoạn thẳng $MN$ không phụ thuộc vào việc chọn cạnh nào của tứ giác $ABCD$ để kẻ đường thẳng song song với nó.

**Nhận xét.** Tòa soạn thành thực xin lỗi bạn đọc, do sơ suất đã để nhầm lẫn tên gọi tâm hai đường tròn. Nhiều bạn đã chỉ rõ sự nhầm lẫn này và tự sửa trước khi trình bày lời giải. Các bạn có lời giải tốt: Phạm Đức Hiệp (Hải Phòng), Hàn Thế Anh, Nguyễn Thị Hồng Phượng, Vũ Quốc Mỹ, Trần Ngọc Tuấn Anh (Hà Nội), Nguyễn Minh Khang (Vĩnh Phúc), Đỗ Thị Ngọc Quỳnh (Hải Dương), Nguyễn Văn Trung (Thanh Hóa), Đặng Tuấn Hiệp (Gia Lai).

*NGUYỄN ĐĂNG PHÁT*

---

## Bài T10/277

*Cho tứ diện $ABCD$ nội tiếp mặt cầu. Gọi $G$ là trọng tâm của $ABCD$. Các đường thẳng $GA, GB, GC, GD$ lần lượt cắt mặt cầu tại điểm thứ hai $A_1, B_1, C_1, D_1$. Chứng minh rằng $V_{ABCD} \le V_{A_1 B_1 C_1 D_1}$. Đẳng thức xảy ra khi nào?*

**Lời giải** *(theo bạn Nguyễn Đắc Tùng, 12A3, THPT chuyên Vĩnh Phúc)*. Gọi $(O, R)$ là mặt cầu ngoại tiếp tứ diện. Ta có:
$$GA_1 \cdot GA = GB_1 \cdot GB = GC_1 \cdot GC = GD_1 \cdot GD = R^2 - OG^2.$$
Theo công thức Lepnit ta có:
$$GA^2 + GB^2 + GC^2 + GD^2 = 4(R^2 - OG^2).$$
Từ đó, kết hợp với bất đẳng thức Côsi ta có:
$$4 = \frac{4(R^2 - OG^2)}{R^2 - OG^2} = \frac{GA^2 + GB^2 + GC^2 + GD^2}{R^2 - OG^2} = \frac{GA}{GA_1} + \frac{GB}{GB_1} + \frac{GC}{GC_1} + \frac{GD}{GD_1} \ge 4\sqrt[4]{\frac{GA \cdot GB \cdot GC \cdot GD}{GA_1 \cdot GB_1 \cdot GC_1 \cdot GD_1}}.$$
Từ đó suy ra:
$$GA_1 \cdot GB_1 \cdot GC_1 \cdot GD_1 \ge GA \cdot GB \cdot GC \cdot GD \qquad (1)$$
Mặt khác vì $G$ là trọng tâm $ABCD$ nên ta có:
$$\begin{aligned}
\frac{V_{A_1 B_1 C_1 D_1}}{V_{ABCD}} &= \frac{V_{G B_1 C_1 D_1}}{4V_{GBCD}} + \frac{V_{G C_1 D_1 A_1}}{4V_{GCDA}} + \frac{V_{G D_1 A_1 B_1}}{4V_{GDAB}} + \frac{V_{G A_1 B_1 C_1}}{4V_{GABC}} \\
&= \frac{1}{4}\left(\frac{GB_1 \cdot GC_1 \cdot GD_1}{GB \cdot GC \cdot GD} + \frac{GC_1 \cdot GD_1 \cdot GA_1}{GC \cdot GD \cdot GA} + \frac{GD_1 \cdot GA_1 \cdot GB_1}{GD \cdot GA \cdot GB} + \frac{GA_1 \cdot GB_1 \cdot GC_1}{GA \cdot GB \cdot GC}\right) \\
&\ge \frac{1}{4} \cdot 4\sqrt[4]{\left(\frac{GA_1 \cdot GB_1 \cdot GC_1 \cdot GD_1}{GA \cdot GB \cdot GC \cdot GD}\right)^3} \ge 1 \quad \text{(Theo (1))}.
\end{aligned}$$
Từ đó suy ra:
$$V_{A_1 B_1 C_1 D_1} \ge V_{ABCD} \qquad (2)$$
Đẳng thức xảy ra ở (2) $\iff$ Đẳng thức xảy ra ở (1) $\iff GA = GB = GC = GD \iff G \equiv O \iff ABCD$ gần đều.

**Nhận xét.** Bài này có 80 bạn tham gia giải, tất cả đều giải đúng. Các bạn có lời giải tốt: Phạm Hưng Trà (Nghệ An), Nguyễn Việt Hà (Lào Cai), Hoàng Tuấn Anh (Phú Thọ), Chu Ngọc Hưng (Hải Dương), Hàn Ngọc Sơn (Thanh Hóa), Nguyễn Văn Triết (Đà Nẵng).

*NGUYỄN MINH HÀ*

---

## Bài L1/277

*Cho mạch điện có sơ đồ như hình vẽ. Biết $Z_L = 100\,\Omega$; $Z_C = 200\,\Omega$; $Z_{C'} = 200\,\Omega$; $R_A \approx 0$. Hai đầu $A, B$ của mạch được nối với hiệu điện thế xoay chiều $u = U\sqrt{2}\sin\omega t\ (\text{V})$. Biết rằng khi nối $K$ vào đầu $A$ thì ampe kế chỉ $0{,}5\text{ A}$ và qua tụ $C$ có dòng điện $i = I\sqrt{2}\sin\left(\omega t + \dfrac{\pi}{3}\right)\ (\text{A})$. Hỏi khi chuyển $K$ sang nối với đầu $B$ thì số chỉ của ampe kế có còn là $0{,}5\text{ A}$ nữa không? Vẽ giản đồ véctơ chính xác khi $K$ nối với $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/figures/fig-l1-277-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/277">
</figure>

**Hướng dẫn giải.** Khi $K$ nối với $A$, sơ đồ mắc các phần tử là $[(R\text{ nt }L) \parallel C']\text{ nt }C$.

Giản đồ véctơ là hình 1:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/figures/fig-l1-277-hinh1.svg' | relative_url }}" alt="Giản đồ véctơ Hình 1 Bài L1/277">
  <figcaption>Hình 1</figcaption>
</figure>

$\vec{I} = \vec{I}_A + \vec{I}_R$; $\alpha = (\vec{U}_L, \vec{U}_{C'})$ (góc có cạnh vuông góc); $\vec{U}_L \perp \vec{U}_R \implies$:
$$I^2 = I_A^2 + I_R^2 - 2I_A I_R \cos\alpha = I_A^2 + I_R^2 - 2I_A I_R \cdot \frac{U_L}{U_{C'}} = I_A^2 + I_R^2 - 2I_R^2 \cdot \frac{Z_L}{Z_{C'}} = I_A^2$$
$$\implies I = I_A \implies U_C = IZ_C = I_A Z_{C'} = U_{C'} = 100\text{ V} \implies \triangle ADB \text{ cân} \implies \widehat{DAB} = \widehat{DBA} = 30^\circ$$
$$\implies U = 2U_C \frac{\sqrt{3}}{2} = 100\sqrt{3}\ (\text{V}).$$
Mặt khác $(\vec{I}_A, \vec{I}) = 90^\circ - (60^\circ - 30^\circ) = 60^\circ \implies I = I_A = I_R = 0{,}5\text{ A}$ và $\vec{I}_R \parallel \vec{U} \implies \vec{U}_R \parallel \vec{U}$, và:
$$R = \frac{U_R}{I_R} = \frac{U_C \cos 30^\circ}{I_R} = 100\sqrt{3}\ (\Omega).$$

Xét khi $K$ nối với $B$, sơ đồ mắc phần tử là $R\text{ nt }L\text{ nt }(C \parallel C')$. Ta có giản đồ véctơ như hình 2 (Do $Z_C = Z_{C'}$ nên $I_A = I_C$ và $\vec{I}_A$ cùng pha $\vec{I}_C$; $\vec{U} = \vec{U}_R + \vec{U}_L + \vec{U}_C = \vec{U}_R$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/figures/fig-l1-277-hinh2.svg' | relative_url }}" alt="Giản đồ véctơ Hình 2 Bài L1/277">
  <figcaption>Hình 2</figcaption>
</figure>

Ngoài ra ta có $I_A = I_C = \dfrac{I}{2} = \dfrac{U_R}{2R} = \dfrac{U}{2R} = 0{,}5\text{ A}$. Số chỉ của ampe kế vẫn là $0{,}5\text{ A}$ như trước.

**Nhận xét.** Các em có lời giải đúng (tính đúng và vẽ giản đồ véctơ đầy đủ): Lê Anh Vũ (Đà Nẵng), Châu Hoàng Huy (Đồng Tháp), Nguyễn Trung Hiếu (Tuyên Quang), Nguyễn Kim Huy (Đồng Nai), Trần Tấn Lộc (Tiền Giang), Phạm Hồng Chính, Hoàng Anh Tài (Yên Bái), Nguyễn Kim Thắng, Nguyễn Hà Thanh, Lê Thị Thu Hường, Lê Khánh Hùng (Vĩnh Phúc).

*MAI ANH*

---

## Bài L2/277

*Trên mặt nước, chiết suất $n = 4/3$, có một thước gỗ mỏng, được khắc vạch đến milimét. Một lăng kính thủy tinh hình lăng trụ đứng mà tiết diện thẳng là một tam giác $ABC$ vuông tại $A$, $\widehat{C} = 30^\circ$, mặt chứa $AC$ được bôi đen. Đặt lăng kính lên thước sao cho cạnh qua $B$ trùng vạch số $0$, cho cạnh qua $C$ trùng vạch số $40$ và mặt đáy chứa $BC$ của lăng kính chạm vào mặt nước. Đặt mắt trong không khí nhìn vào mặt chứa $AB$ thì chỉ có thể nhìn được đến vạch số $31$ của thước. Hãy giải thích hiện tượng và tính chiết suất của thủy tinh.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/281/figures/fig-l2-277.svg' | relative_url }}" alt="Hình vẽ Bài L2/277">
</figure>

**Hướng dẫn giải.** Ánh sáng đi từ các vạch của thước (trong nước) vào thủy tinh (có chiết suất lớn hơn chiết suất của nước) nên chùm khúc xạ chỉ đi trong hình nón tròn xoay có góc mở là $2\alpha$, mà $\alpha$ thỏa mãn:
$$\sin\alpha = \frac{n_{\text{nước}}}{n_{\text{t tinh}}} = \frac{4}{3 n_{\text{t tinh}}}.$$
Một số tia sáng đi từ một vạch nào đó của thước vào lăng kính, nếu đến được mặt $AB$ thì sẽ khúc xạ qua mặt này đến mắt và mắt sẽ nhìn thấy vạch đó, còn nếu đi vào mặt $AC$ thì sẽ bị hấp thụ hết nên không đến được mắt, mắt sẽ không nhìn thấy. Vậy vạch cuối cùng mắt còn nhìn thấy sẽ là vạch có tia ngoài cùng của chùm khúc xạ đi qua $A$ (tia $IA$, xem hình vẽ).

Từ hình vẽ ta có: $\sin\alpha = \dfrac{HI}{AI}$.

Theo đề bài: $BC = 40\text{ mm} \implies AB = 20\text{ mm} \implies BH = 10\text{ mm}$.

Từ đó $AH = 10\sqrt{3}\text{ mm}$, $HI = BI - BH = 31 - 10 = 21\text{ mm}$ *(trong bản in ghi nhầm $BC - BH$)*. Suy ra:
$$\sin\alpha = \frac{21}{\sqrt{741}} \approx 0{,}77 \implies n_{\text{thủy tinh}} = \frac{4}{3 \cdot 0{,}77} \approx 1{,}73.$$
Lưu ý rằng với điều kiện của bài toán thì tia $IA$ sẽ ló ra được khỏi mặt $AB$ mà không bị phản xạ toàn phần.

**Nhận xét.** Các em có lời giải đầy đủ và đúng: Hoàng Anh Vũ (Quảng Nam), Vũ Xuân Tiến (Bắc Ninh), Lê Minh Nguyên, Lê Ngọc Tuấn, Đào Vinh Quang (Nghệ An), Trần Trọng (Thanh Hóa), Trần Minh Khuê, Lê Khánh Hùng (Vĩnh Phúc), Châu Hoàng Huy (Đồng Tháp), Hoàng Trọng Huy (Yên Bái).

*MAI ANH*
