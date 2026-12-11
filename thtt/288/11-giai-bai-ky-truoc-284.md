---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 284)"
slug: "11-giai-bai-ky-truoc-284"
section: "Giải bài kì trước"
author: "Tòa soạn"
issue: 288
month: "06"
year: 2001
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/288/11-giai-bai-ky-truoc-284/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/photos/banner-giai-bai.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/284

*Cho số nguyên dương $n$ và số nguyên tố $p$ lớn hơn $n + 1$. Hỏi phương trình sau có nghiệm nguyên không:*
$$1 + \frac{x}{n + 1} + \frac{x^2}{2n + 1} + \dots + \frac{x^p}{pn + 1} = 0.$$

**Lời giải.** Ta có phương trình đã cho tương đương với phương trình sau:
$$a_p x^p + \dots + a_2 x^2 + a_1 x + a_0 = 0, \qquad (1)$$
trong đó $a_i = \dfrac{(n + 1)(2n + 1)\dots(pn + 1)}{in + 1} \in \mathbb{Z}$; $i = 0, 1, \dots, p$.

Từ giả thiết suy ra $(p, n) = 1$, do đó dễ thấy khi chia $p$ số $in + 1$ ($i = 0, 1, \dots, p - 1$, và $pn + 1 \equiv 1$) cho $p$ ta được $p$ số dư phân biệt. Vì vậy có đúng một số $k \in \{1, 2, \dots, p\}$ thỏa mãn $(kn + 1) \vdots p$.

Hơn nữa, dễ thấy $k \ne 1$ và $0 < kn + 1 < p^2 \Rightarrow kn + 1 \not\vdots p^2$.

Vậy với số $k$ đó ta có $a_k \not\vdots p$, đồng thời $p$ hệ số còn lại (trong đó có $a_1, a_0$) của phương trình $(1)$ đều chia hết cho $p$ nhưng không chia hết cho $p^2$ $(*)$.

Giả sử phương trình $(1)$ có nghiệm nguyên $x = c$, ta có:
$$a_p c^p + \dots + a_2 c^2 + a_1 c + a_0 = 0,$$
$a_i \vdots p \;\forall i \in \{0, 1, \dots, p\},\; i \ne k,\; k \ne 0, 1$.

Suy ra $a_k c^k \vdots p$ ($p$ nguyên tố) $\Rightarrow c^k \vdots p \Rightarrow c \vdots p \Rightarrow a_i c^i \vdots p^2 \;\forall i \in \{2, \dots, p\}$ đồng thời $a_1 c \vdots p^2$ (vì $a_1 \vdots p$ và $c \vdots p$).

Từ đó suy ra $a_0 \vdots p^2$. Điều này mâu thuẫn với $(*)$. Suy ra $(1)$ không có nghiệm nguyên. Do đó phương trình đã cho không có nghiệm nguyên. — **TỐ NGUYÊN**

## Bài T2/284

*Cho các số thực $x, y$ thỏa mãn điều kiện $(x + \sqrt{1 + y^2})(y + \sqrt{1 + x^2}) = 1$. Chứng minh rằng:*
$$(x + \sqrt{1 + x^2})(y + \sqrt{1 + y^2}) = 1.$$

**Lời giải.** Ta có
$$\begin{aligned}
(x - \sqrt{1 + y^2})(y - \sqrt{1 + x^2}) &= 2xy + 2\sqrt{(1 + x^2)(1 + y^2)} - (x + \sqrt{1 + y^2})(y + \sqrt{1 + x^2}) \\
&= 2xy + 2\sqrt{(1 + x^2)(1 + y^2)} - 1. \qquad (*)
\end{aligned}$$
Nhân từng vế của $(*)$ với đẳng thức đã cho ta được:
$$(x^2 - 1 - y^2)(y^2 - 1 - x^2) = 2xy + 2\sqrt{(1 + x^2)(1 + y^2)} - 1$$
$$\iff 1 - (x^2 - y^2)^2 = 2xy + 2\sqrt{(1 + x^2)(1 + y^2)} - 1$$
$$\iff 2(1 - xy) = 2\sqrt{(xy - 1)^2 + (x + y)^2} + (x^2 - y^2)^2$$
$$\Rightarrow 1 - xy \ge \sqrt{(xy - 1)^2 + (x + y)^2} \ge |1 - xy| \Rightarrow x + y = 0 \Rightarrow x = -y.$$
Từ đó sẽ có: $(x + \sqrt{1 + x^2})(y + \sqrt{1 + y^2}) = (x + \sqrt{1 + y^2})(y + \sqrt{1 + x^2}) = 1$.

*Nhận xét:* Một số bạn chỉ ra hai hệ thức là tương đương nhau. Nhiều bạn trên cả nước giải tốt và diễn đạt gọn. — **LÊ THỐNG NHẤT**

## Bài T3/284

*Tìm giá trị nhỏ nhất và lớn nhất của biểu thức $\dfrac{(1 + x)^8 + 16x^4}{(1 + x^2)^4}$, trong đó $x$ là số thực.*

**Lời giải.** *(của nhiều bạn)*

Sử dụng bất đẳng thức quen biết $A^4 + B^4 \ge \dfrac{(A^2 + B^2)^2}{2} \ge \dfrac{(A + B)^4}{8} \;\;(*)$.

Cho $A = (1 + x)^2$ và $B = -2x$, ta có:
$$\frac{(1 + x)^8 + 16x^4}{(1 + x^2)^4} \ge \frac{(1 + x^2)^4}{8(1 + x^2)^4} = \frac{1}{8}.$$
Đẳng thức chỉ xảy ra khi $A = B$, tức là khi $x = -2 \pm \sqrt{3}$.

Áp dụng $(*)$ có:
$$(1 + x^2)^4 \ge \left(\frac{(1 + x)^2}{2}\right)^4 \ge \frac{(1 + x)^8}{16}, \qquad (1)$$
$$(1 + x^2)^4 = \left(1 + x^2 - 2|x| + 2|x|\right)^4 = \left((1 - |x|)^2 + 2|x|\right)^4 \ge 16x^4. \qquad (2)$$
Từ $(1), (2)$ có $\dfrac{(1 + x)^8 + 16x^4}{(1 + x^2)^4} \le 16 + 1 = 17$, với đẳng thức xảy ra chỉ khi $x = 1$.

Tóm lại giá trị nhỏ nhất của biểu thức đã cho là $\dfrac{1}{8}$ khi $x = -2 \pm \sqrt{3}$ và giá trị lớn nhất là $17$ khi $x = 1$.

*Nhận xét:* Đa số các bạn giải đúng và ngắn gọn. Bạn Nguyễn Trường Thọ (8A2, THCS Phong Châu, Phù Ninh, Phú Thọ) có đưa ra và giải một bài toán tổng quát hơn. — **VŨ ĐÌNH HÒA**

## Bài T4/284

*Cho đường tròn tâm $O$ bán kính $R$ và dây cung $BC < 2R$. Điểm $A$ chuyển động trên cung lớn $BC$, điểm $D$ chuyển động trên cung nhỏ $BC$. Hãy xác định vị trí của điểm $A$ và $D$ để tổng $\dfrac{1}{DA} + \dfrac{1}{DB} + \dfrac{1}{DC}$ đạt giá trị nhỏ nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p15-t4-284-duong-tron.svg' | relative_url }}" alt="Hình vẽ bài T4/284">
</figure>

**Lời giải.** Với $A, D$ bất kì thì $AD \le 2R$. Với mỗi điểm $D$ trên cung nhỏ $BC$ ta luôn chọn được điểm $A$ trên cung lớn $BC$ sao cho $AD = 2R$ để $\dfrac{1}{AD} = \dfrac{1}{2R}$ là nhỏ nhất $(1)$.

Kẻ $DH \perp BC$ tại $H$. Kẻ đường kính $EF \perp BC$ tại $K$ (xem hình) thì $E, F, K$ là các điểm cố định. Do $\angle ABD = \angle CHD = 90^\circ$ và $\angle DAB = \angle DCB$ (cùng chắn cung $BD$) nên $\triangle ABD \sim \triangle CHD$, suy ra:
$$\frac{DB}{DA} = \frac{DH}{DC} \iff DB \cdot DC = 2R \cdot DH. \qquad (2)$$
Ta có $DH + OK \le OD = OE = EK + OK \Rightarrow DH \le EK \qquad (3)$.

Sử dụng bất đẳng thức Côsi và $(2), (3)$ ta được:
$$\frac{1}{DB} + \frac{1}{DC} \ge 2\sqrt{\frac{1}{DB \cdot DC}} = \frac{2}{\sqrt{2R \cdot DH}} \ge \frac{2}{\sqrt{2R \cdot EK}}. \qquad (4)$$
Từ $(1), (4)$ có:
$$\frac{1}{DA} + \frac{1}{DB} + \frac{1}{DC} \ge \frac{1}{2R} + \frac{2}{\sqrt{2R \cdot EK}} = \frac{1}{2R} + \frac{2}{BE} \qquad (5)$$
(trong tam giác vuông $EBF$ với đường cao $BK$ có $EF \cdot EK = BE^2$).

Vế phải của $(5)$ là hằng số. Dấu đẳng thức ở $(5)$ xảy ra $\iff$ dấu đẳng thức ở $(3)$ và $(4)$ xảy ra $\iff DA$ trùng với đường kính $EF$ ($EF \perp BC$).

*Nhận xét:* Có nhiều cách tìm giá trị nhỏ nhất của $T = \dfrac{1}{DB} + \dfrac{1}{DC}$ (dùng diện tích, kéo dài đoạn $BD$, hoặc định lí Ptôlêmê cho tứ giác $BFCD$). Lưu ý tránh sai lầm vội kết luận khi vế phải chưa là hằng số. Nhiều bạn trên cả nước có lời giải tốt. — **VIỆT HẢI**

## Bài T5/284

*Tam giác $ABC$ có các đường phân giác trong $AD, BE, CF$ cắt nhau tại điểm $Q$. Chứng minh rằng nếu bán kính các đường tròn nội tiếp các tam giác $AQF, BQD, CQE$ bằng nhau thì tam giác $ABC$ là đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p16-t5-284-tam-giac.svg' | relative_url }}" alt="Hình vẽ bài T5/284">
</figure>

**Lời giải.** Gọi $O_1, O_2, O_3$ là tâm các đường tròn nội tiếp các tam giác $AQF, BQD$ và $CQE$ tương ứng. Kéo dài $QO_1, QO_2, QO_3$ lần lượt cắt $AB, BC, CA$ tại $M, N, P$. Theo giả thiết bán kính các đường tròn nội tiếp các tam giác $AQF, BQD, CQE$ bằng nhau nên suy ra:
$$O_1 O_2 \parallel AD,\quad O_1 O_3 \parallel CF,\quad O_2 O_3 \parallel BE. \qquad (1)$$
Mặt khác $\dfrac{MO_1}{MQ} = \dfrac{NO_2}{NQ} = \dfrac{PO_3}{PQ}$ (đều bằng $\dfrac{r_n}{r}$ ở đó $r_n$ là bán kính các đường tròn nội tiếp nói trên còn $r$ là bán kính đường tròn nội tiếp $\triangle ABC$). Suy ra:
$$O_1 O_2 \parallel MN,\quad O_1 O_3 \parallel MP,\quad O_2 O_3 \parallel NP. \qquad (2)$$
Từ $(1)$ và $(2)$ ta có $MN \parallel AD$, $NP \parallel BE$ và $MP \parallel CF$.

Kéo dài $MQ$ cắt $NP$ tại $H$, $BQ$ cắt $MN$ tại $K$. Ta có $\dfrac{MQ}{QH} = \dfrac{MK}{KN} \;\;(3)$. Mặt khác $\dfrac{MK}{AQ} = \dfrac{KN}{QD}$ ($= \dfrac{BK}{BQ}$) nên $\dfrac{MK}{KN} = \dfrac{AQ}{QD} \;\;(4)$. Từ $(3)$ và $(4)$ suy ra $\dfrac{MQ}{QH} = \dfrac{AQ}{QD} \;\;(5)$.

Từ tính chất đường phân giác ta có $\dfrac{AQ}{QD} = \dfrac{AB}{BD} = \dfrac{AC}{DC} = \dfrac{AB + AC}{BC} \;\;(6)$.

Mặt khác $\angle MNQ = \angle NQD$, $\angle PNQ = \angle BQN$ mà $\angle BQN = \angle NQD$ nên $\angle MNQ = \angle PNQ$ tức $NQ$ là phân giác $\triangle MNP$. Tương tự $MQ$ cũng là phân giác $\triangle MNP$ nên $Q$ là tâm đường tròn nội tiếp $\triangle MNP$. Cũng theo tính chất đường phân giác có:
$$\frac{MQ}{QH} = \frac{MN}{NH} = \frac{MP}{HP} = \frac{MN + MP}{NP}. \qquad (7)$$
Từ $(5), (6)$ và $(7)$ ta có $\dfrac{AB + AC}{BC} = \dfrac{MN + MP}{NP} \Rightarrow \dfrac{NP}{BC} = \dfrac{MN + MP + NP}{AB + AC + BC}$.
Tương tự $\dfrac{MN}{AB} = \dfrac{MP}{AC} = \dfrac{MN + MP + NP}{AB + BC + AC}$, nên $\triangle MNP \sim \triangle ABC$.
Từ đó $\angle NMP = \angle BAC = \angle A$. Mặt khác $\angle NMP = \angle AQF = \dfrac{\hat{A}}{2} + \dfrac{\hat{C}}{2}$. Suy ra $\dfrac{\hat{A}}{2} = \dfrac{\hat{C}}{2}$ tức $\hat{A} = \hat{C}$. Tương tự $\hat{B} = \hat{C}$. Vậy $\triangle ABC$ đều.

*Nhận xét:* Các bạn Lê Bảo Khánh (Hà Tây), Nguyễn Quang Tùng (Hà Nội), Trần Xuân Dũng (Hải Phòng), Nguyễn Đăng Hợp (Nam Định) giải tốt bài này. — **VŨ KIM THỦY**

## Bài T6/284

*Chứng minh rằng không tồn tại đa thức $P(x)$ bậc lớn hơn $1$ thỏa mãn điều kiện: với mọi $x$, nếu $P(x)$ là số nguyên thì $P(x + 1)$ cũng là số nguyên.*

**Lời giải.** *(của Nguyễn Dư Thái, 12CT, ĐHKH Huế, Thừa Thiên Huế và một số bạn khác)*

Giả sử đa thức $P(x)$ có bậc $n \ge 2$ và hệ số cao nhất dương thỏa mãn điều kiện đã cho, ta gọi là có tính chất $(*)$.
Đặt $\Delta^1 P(x) = P(x + 1) - P(x)$, $\Delta^2 P(x) = \Delta^1 P(x + 1) - \Delta^1 P(x)$, ..., thì các đa thức $\Delta^1 P(x), \Delta^2 P(x), \dots$ cũng có tính chất $(*)$.
Đặc biệt, đa thức bậc hai $\Delta^{n-2} P(x) = ax^2 + bx + c$ ($a > 0$) cũng có tính chất $(*)$. Bằng cách đặt $x + \dfrac{b}{2a} = t$; $\dfrac{4ac - b^2}{4a} = d$, ta có đa thức $f(t) = at^2 + d$ cũng có tính chất $(*)$. Suy ra $g(t) = f(t + 1) - f(t) = 2at + a$ cũng có tính chất $(*)$.
Giả sử $g(t_0) \in \mathbb{Z} \Rightarrow g(t_0 + 1) \in \mathbb{Z} \Rightarrow g(t_0 + 1) - g(t_0) = 2a \in \mathbb{Z}$. Rõ ràng $\exists n \in \mathbb{N}$ sao cho $y = \sqrt{\dfrac{n - d}{a}}$ là số vô tỉ. Khi đó:
$$f(y) = a \cdot \frac{n - d}{a} + d = n \in \mathbb{Z},$$
$$f(y + 1) = f(y) + 2ay + a \text{ là số vô tỉ (mâu thuẫn). Đpcm.}$$

*Nhận xét:* Nhiều bạn trên cả nước có lời giải tốt. — **NGUYỄN VĂN MẬU**

## Bài T7/284

*Chứng minh rằng phương trình $16x^5 - 20x^3 + 5x + 2 = 0 \;\;(1)$ có nghiệm duy nhất và tìm nghiệm đó.*

**Lời giải.** *(của bạn Trần Minh Mẫn, 10T, THPT Lương Văn Tụy, Ninh Bình và một số bạn khác)*

Với $x \in [-1, 1]$, đặt $x = \cos\varphi$, $0 \le \varphi \le \pi$, khi đó phương trình $(1)$ tương đương $\cos 5\varphi + 2 = 0$. Như vậy $(1)$ không có nghiệm $x \in [-1, 1]$.

Trường hợp $|x| > 1$, tồn tại duy nhất $u \in \mathbb{R}$, $|u| > 1$ mà $x = \dfrac{1}{2}\left(u + \dfrac{1}{u}\right)$ ($u = x + \sqrt{x^2 - 1}$ nếu $x > 1$, $u = x - \sqrt{x^2 - 1}$ nếu $x < -1$), khi đó:
$$16x^5 = \frac{1}{2}\left[\left(u^5 + \frac{1}{u^5}\right) + 5\left(u^3 + \frac{1}{u^3}\right) + 10\left(u + \frac{1}{u}\right)\right] = \frac{1}{2}\left(u^5 + \frac{1}{u^5}\right) + 20x^3 - 5x.$$
Do đó $(1)$ tương đương với $\dfrac{1}{2}\left(u^5 + \dfrac{1}{u^5}\right) + 2 = 0$. Giải phương trình trên ta có $u^5 = -2 - \sqrt{3}$.
Vậy phương trình $(1)$ có duy nhất một nghiệm thực:
$$x = \frac{1}{2}\left(\sqrt[5]{-2 - \sqrt{3}} + \sqrt[5]{-2 + \sqrt{3}}\right).$$

*Nhận xét:* $T_n(x)$ là đa thức Trêbưsép loại 1 bậc $n$, phương trình $(1)$ có dạng $T_5(x) + 2 = 0$. Nhiều bạn trên cả nước có lời giải tốt. — **NGUYỄN MINH ĐỨC**

## Bài T8/284

*Cho dãy số $(x_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi $x_0 = a$ và $x_{n+1} = \dfrac{2^{x_n}(x_n\ln 2 - 1) + 1}{2^{x_n}\ln 2 - 1}$. Hãy tìm giới hạn (theo $a$) của dãy trên.*

**Lời giải.** *(của bạn Lương Thế Nhân, 12T, NK ĐHQG Tp Hồ Chí Minh)*

Xét $f(x) = \dfrac{2^x(x\ln 2 - 1) + 1}{2^x\ln 2 - 1} = x + \dfrac{x + 1 - 2^x}{2^x\ln 2 - 1}$.
Ta có: $f'(x) = -\dfrac{2^x(\ln 2)^2(x + 1 - 2^x)}{(2^x\ln 2 - 1)^2}$.

Bảng biến thiên của $f(x)$ như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p18-t8-284-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên hàm số f(x)">
</figure>

Như vậy:
- Nếu $a = \log_2(\log_2 e)$ thì dãy không xác định.
- Nếu $a < \log_2(\log_2 e)$ thì $x_1 = f(x_0) = f(a) \le 0 \Rightarrow x_2 = f(x_1) \le f(0) = 0, \dots, x_n = f(x_{n-1}) \le f(0) = 0 \;\forall n \in \mathbb{N}^*$.
Lại có $x_n - x_{n-1} = \dfrac{x_{n-1} + 1 - 2^{x_{n-1}}}{2^{x_{n-1}}\ln 2 - 1} \ge 0$. Vậy $(x_n)$ là dãy tăng và bị chặn trên bởi $0$. Suy ra tồn tại $\lim\limits_{n \to +\infty} x_n = \alpha$. Dễ kiểm tra $\alpha + 1 = 2^\alpha \Rightarrow \alpha = 0$ (do $\alpha \le 0$).
- Nếu $a > \log_2(\log_2 e)$ thì $x_1 = f(x_0) = f(a) \ge 1$. Vậy $x_n = f(x_{n-1}) \ge f(1) = 1 \;\forall n \in \mathbb{N}^*$ mà $x_n - x_{n-1} \le 0$ vì $x_{n-1} \ge 1$. Do đó dãy $(x_n)$ giảm và bị chặn dưới bởi $1$. Vì vậy tồn tại $\lim\limits_{n \to +\infty} x_n = \beta$. Suy ra $\beta + 1 = 2^\beta \Rightarrow \beta = 1$ (do $\beta \ge 1$).

*Kết luận:* Nếu $a < \log_2(\log_2 e)$ thì $\lim\limits_{n \to \infty} x_n = 0$; nếu $a > \log_2(\log_2 e)$ thì $\lim\limits_{n \to \infty} x_n = 1$; nếu $a = \log_2(\log_2 e)$ dãy không xác định. — **ĐẶNG HÙNG THẮNG**

## Bài T9/284

*Cho ba đường tròn $(O_1, R_1)$, $(O_2, R_2)$ và $(O_3, R_3)$ với $R_3 < R_1 \le R_2$, cùng tiếp xúc với đường thẳng $d$ và đôi một tiếp xúc ngoài với nhau. Gọi $M, N, P$ theo thứ tự là tiếp điểm của đường tròn $(O_3, R_3)$ với $(O_1, R_1)$, $(O_2, R_2)$ và $d$. Chứng minh rằng diện tích tam giác $MNP$ bằng $\dfrac{2R_3^2 R_1 R_2}{(R_3 + R_1)(R_3 + R_2)}$.*

**Lời giải.** *(của bạn Kim Đình Thái, 11A1, PTCT–Tin, ĐHSP Hà Nội)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p18-t9-284-ba-duong-tron.svg' | relative_url }}" alt="Ba đường tròn đôi một tiếp xúc ngoài và cùng tiếp xúc đường thẳng d">
</figure>

Giả sử $d$ tiếp xúc với $(O_1), (O_2)$ lần lượt tại $A, B$. Giả sử $PM \cap (O_1, R_1) = C \ne M$; $PN \cap (O_2, R_2) = D \ne N$. Dễ thấy $CA, DB$ là đường kính của $(O_1, R_1)$, $(O_2, R_2)$.

Nhờ định lí Pitago dễ dàng chứng minh được các đẳng thức sau:
$$AP = 2\sqrt{R_1 R_3};\qquad BP = 2\sqrt{R_2 R_3};\qquad AB = 2\sqrt{R_1 R_2}.$$
Vì $AP + BP = AB$ nên: $\sqrt{R_3}(\sqrt{R_1} + \sqrt{R_2}) = \sqrt{R_1 R_2} \qquad (1)$.

Mặt khác $S(MNP) = \dfrac{PM}{PC} \cdot \dfrac{PN}{PD} \cdot S(PCD)$. Vì $PO_3 \parallel AC \parallel BD$ nên $\dfrac{PM}{PC} \cdot \dfrac{PN}{PD} = \dfrac{R_3^2}{(R_1 + R_3)(R_2 + R_3)}$.
Vậy $S(MNP) = \dfrac{R_3^2}{(R_1 + R_3)(R_2 + R_3)} \cdot S(PCD) \qquad (2)$.

Ta có:
$$\begin{aligned}
S(PCD) &= S(ACDB) - S(ACP) - S(BDP) \\
&= \frac{1}{2}(AC + BD)AB - \frac{1}{2}AC \cdot AP - \frac{1}{2}BD \cdot BP \\
&= \frac{1}{2}AC \cdot BP + \frac{1}{2}BD \cdot AP = R_1 \cdot 2\sqrt{R_2 R_3} + R_2 \cdot 2\sqrt{R_1 R_3} \\
&= 2\sqrt{R_3}(\sqrt{R_1} + \sqrt{R_2})\sqrt{R_1 R_2} = 2\sqrt{R_1 R_2} \cdot \sqrt{R_1 R_2} = 2R_1 R_2 \quad \text{(theo (1))}.
\end{aligned}$$
Từ $(2)$ suy ra: $S(MNP) = \dfrac{2R_3^2 R_1 R_2}{(R_1 + R_3)(R_2 + R_3)}$ (đpcm). — **NGUYỄN MINH HÀ**

## Bài T10/284

*Cho hình chóp $SABC$. Chứng minh rằng nếu các trung tuyến của các tam giác $SAB, SBC, SCA$ kẻ từ đỉnh $S$ tạo với các cạnh đáy $AB, BC, CA$ những góc không tù bằng nhau thì diện tích của mỗi mặt bên nhỏ hơn tổng diện tích các mặt bên còn lại.*

**Lời giải.** *(của nhiều bạn)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p19-t10-284-hinh-chop.svg' | relative_url }}" alt="Hình chóp SABC và phép trải mặt bên SB0C0">
</figure>

Gọi $\varphi$ là góc tạo bởi các trung tuyến $SA_0, SB_0, SC_0$ với các cạnh đáy $BC, CA, AB$. Để ý rằng $\varphi \le \dfrac{\pi}{2}$. Vì vai trò của các mặt bên là bình đẳng nên ta chỉ cần chứng minh, chẳng hạn $S(SBC) < S(SCA) + S(SAB) \;\;(1)$.

Từ công thức tính diện tích tam giác:
$$(1) \iff B_0 C_0 \cdot SA_0 < C_0 A_0 \cdot SB_0 + A_0 B_0 \cdot SC_0. \qquad (2)$$
Nhưng $(2)$ và hai BĐT tương tự chính là nội dung của BĐT Ptôlêmê tổng quát đối với một tứ điểm $\{S, A_0, B_0, C_0\}$ bất kì không đồng phẳng.

Trên mặt phẳng $(A_0 B_0 C_0)$ dựng điểm $S'$ sao cho $S'$ nằm khác phía với $A_0$ đối với đường thẳng $(B_0 C_0)$ và $B_0 S' = B_0 S$, $C_0 S' = C_0 S$ (trải mặt $SB_0 C_0$ lên mặt đáy $A_0 B_0 C_0$). Gọi $D = (B_0 C_0) \cap [A_0 S']$, dễ thấy $DS = DS'$, từ đó suy ra $SA_0 < A_0 D + DS = A_0 S'$ và do đó $B_0 C_0 \cdot SA_0 < B_0 C_0 \cdot S'A_0 \;\;(3)$.

Mặt khác, với tứ điểm phẳng $\{S', A_0, B_0, C_0\}$ ta có BĐT Ptôlêmê trong mặt phẳng:
$$B_0 C_0 \cdot S'A_0 \le C_0 A_0 \cdot S'B_0 + A_0 B_0 \cdot S'C_0 \Rightarrow B_0 C_0 \cdot S'A_0 \le C_0 A_0 \cdot SB_0 + A_0 B_0 \cdot SC_0. \qquad (4)$$
Từ $(3)$ và $(4)$ ta thu được $(2)$ (đpcm).

*Nhận xét:* Các bạn Bùi Việt Dũng, Phạm Văn Hùng (ĐHSP Hà Nội), Lưu Vũ Thanh Hương (THPT Phan Bội Châu, Nghệ An) còn chứng minh được bắt buộc $\varphi = \dfrac{\pi}{2}$ (tức tứ diện $SABC$ là tứ diện trực tâm). — **NGUYỄN ĐĂNG PHÁT**

## Bài L1/284

*Một tấm ván có chiều dày $h$ được giữ cố định trong mặt phẳng thẳng đứng. Một viên đạn bay theo phương ngang vuông góc với mặt tấm ván và xuyên qua tấm ván. Vận tốc của viên đạn giảm từ $v_0$ đến $v$. Biết rằng lực cản của tấm ván tỉ lệ với bình phương vận tốc viên đạn. Tính thời gian chuyển động của viên đạn trong tấm ván (bỏ qua tác dụng của trọng lực đối với viên đạn).*

**Hướng dẫn giải.** Do bỏ qua tác dụng của trọng lực nên viên đạn chỉ chịu tác dụng của lực cản $F_c = -kv^2$, với $k$ là hệ số tỉ lệ. Chiếu phương trình định luật II Niutơn lên phương chuyển động ta có:
$$-kv^2 = ma = m\frac{dv}{dt}. \qquad (1)$$
Chọn gốc thời gian là lúc viên đạn bắt đầu xuyên vào tấm ván: lúc $t = 0$, $v = v_0$. Từ $(1)$ ta có:
$$\int_{v_0}^v \frac{dv}{v^2} = -\frac{k}{m}\int_0^t dt \Rightarrow t = \frac{m}{k}\frac{v_0 - v}{v v_0}. \qquad (2)$$
Áp dụng định lí động năng:
$$d\left(\frac{mv^2}{2}\right) = F_c\,dx \Rightarrow \frac{m}{k}\frac{dv}{v} = -dx \Rightarrow \frac{m}{k} = \frac{h}{\ln\dfrac{v_0}{v}}. \qquad (3)$$
Thay $(3)$ vào $(2)$ ta được thời gian viên đạn chuyển động trong tấm ván:
$$t = \frac{h(v_0 - v)}{v_0 v \ln\left(\dfrac{v_0}{v}\right)}.$$
— **MAI ANH**

## Bài L2/284

*Đặt một hiệu điện thế $u = U\sqrt{2}\sin(\omega t)$ với $U, \omega$ không đổi vào đoạn mạch $AB$ (hình bên), người ta thấy khi điều chỉnh biến trở đến giá trị $R = 75\,\Omega$ thì đồng thời có: biến trở $R$ tiêu thụ công suất lớn nhất; thêm bất kì một tụ điện $C'$ nào vào đoạn $NB$, dù nối tiếp hay song song với tụ điện $C$ vẫn thấy $U_{NB}$ giảm. Hãy tính $r, Z_L, Z_C, Z$ biết rằng chúng đều có trị số ($\Omega$) nguyên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/288/figures/p21-l2-284-mach-dien.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/284">
</figure>

**Hướng dẫn giải.** Công suất tiêu thụ trên $R$:
$$P = \frac{U^2 R}{(R + r)^2 + (Z_L - Z_C)^2} = \frac{U^2}{R + \dfrac{(Z_L - Z_C)^2 + r^2}{R} + 2r},$$
và
$$U_{NB} = \frac{U Z_C}{\sqrt{(R + r)^2 + (Z_L - Z_C)^2}} = \frac{U}{\sqrt{\dfrac{(R + r)^2 + Z_L^2}{Z_C^2} - 2\dfrac{Z_L}{Z_C} + 1}}.$$
Theo đề bài $P$ và $U_{NB}$ đạt giá trị cực đại. Muốn vậy phải có:
$$R^2 = (Z_C - Z_L)^2 + r^2 \qquad (1), \qquad Z_C Z_L = (R + r)^2 + Z_L^2 \qquad (2).$$
Từ $(1)$ suy ra $r < R = 75\,\Omega$ và $(Z_L - Z_C)^2 = R^2 - r^2$.
Từ đó tổng trở mạch:
$$Z = \sqrt{(R + r)^2 + (Z_L - Z_C)^2} = \sqrt{2R(R + r)} = \sqrt{150(75 + r)} = 5\sqrt{6(75 + r)}. \qquad (3)$$
Để $r$ và $Z$ là số nguyên thì $75 + r = 6k^2$ $(4)$, với $k$ nguyên. Vì $0 < r < 75\,\Omega$ nên $75 < 6k^2 < 150 \Rightarrow 3{,}53 < k < 5 \Rightarrow k = 4 \Rightarrow r = 21\,\Omega \Rightarrow Z = 120\,\Omega$.

Ngoài ra, từ $(2)$ ta có $Z_L(Z_C - Z_L) = (R + r)^2 \Rightarrow Z_C > Z_L$. Vì vậy từ $(1)$ ta có $Z_C - Z_L = \sqrt{R^2 - r^2} = 72$ và từ $(5)$ tìm được $Z_L = 128\,\Omega$ và $Z_C = 200\,\Omega$. — **MAI ANH**

> **Đón đọc THTT số 289 (7–2001):**
> - Mùa hè đã đến, mời các bạn tham gia Cuộc thi Vui hè 2001 của THTT và giải trí bằng các bài toán vui, ngụy biện.
> - Trong hội họa có ẩn giấu đường xoắn ốc vàng?
> - Kết quả kì thi chọn học sinh giỏi toán quốc gia THPT năm 2000.
> - Nhìn ra thế giới: Đề thi Olympic toán của Singapo.
> - Các bài đọc nâng cao kiến thức: *Một dạng mở rộng của bất đẳng thức Nesbit*; *Thiết lập bất đẳng thức mới từ bất đẳng thức Ptôlêmê*. — *THTT*
