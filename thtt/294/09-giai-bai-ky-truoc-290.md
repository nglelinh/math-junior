---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 290)"
slug: "09-giai-bai-ky-truoc-290"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 294
month: "12"
year: 2001
magazine_pages: "14–21, 11"
pages: "14–21, 11"
lang: vi
permalink: /thtt/294/09-giai-bai-ky-truoc-290/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/290
*Tìm tất cả các cặp số nguyên dương $a, b$ sao cho $a + b^2$ chia hết cho $a^2 b - 1$.*

**Lời giải** *(của Nguyễn Đức Phương, 9A, NK Trần Phú, Hải Phòng)*.
Theo đề bài $a + b^2 = k(a^2 b - 1)$ ($k \in \mathbb{N}^*$) $\iff a + k = b(ka^2 - b) \iff a + k = mb$ $(1)$ với số nguyên $m$ mà $m + b = ka^2$ $(2)$.
Từ (1), (2) có $(m - 1)(b - 1) = mb - b - m + 1 = a + k - ka^2 + 1$ hay:
$$(m - 1)(b - 1) = (a + 1)(k + 1 - ka). \qquad (3)$$
Vì $m > 0$ theo (1) nên $(m - 1)(b - 1) \ge 0$, từ (3) suy ra $k + 1 - ka \ge 0 \implies k + 1 \ge ka \implies 1 \ge k(a - 1) \implies k(a - 1) = 0$ hoặc $k(a - 1) = 1$, tức là $a = 1$ hoặc $a = 2, k = 1$.
- Nếu $a = 1$ từ (3) suy ra $(m - 1)(b - 1) = 2$ nên chỉ có thể $b = 2$ hoặc $b = 3$. Ta có nghiệm $(a, b)$ là $(1, 2)$ và $(1, 3)$.
- Nếu $a = 2, k = 1$ ta có $(m - 1)(b - 1) = 0$. Khi $m = 1$ từ (1) suy ra $(a, b) = (2, 3)$. Khi $b = 1 \implies (a, b) = (2, 1)$.

Thử lại các cặp số $(a, b)$ thỏa mãn đề bài là $(1, 2),\; (1, 3),\; (2, 3),\; (2, 1)$.

**Nhận xét.** Ngoài bạn Phương, nhiều bạn ở Hòa Bình, Phú Thọ, Hải Phòng, Hải Dương, Hưng Yên, Nam Định tìm được đúng 4 cặp số nêu trên. — *TỐ NGUYÊN*

## Bài T2/290
*Cho $n$ ($n \ge 2$) số $a_1, a_2, \dots, a_n$ sao cho $0 \le a_i \le 1$ với mọi $i = 1, 2, \dots, n$. Chứng minh rằng:*
$$\frac{a_1}{a_2 a_3 \dots a_n + 1} + \frac{a_2}{a_1 a_3 \dots a_n + 1} + \dots + \frac{a_n}{a_1 a_2 \dots a_{n-1} + 1} \le n - 1.$$

**Lời giải.** Do $0 \le a_i \le 1$, ta có $a_1 a_2 \dots a_{i-1} a_{i+1} \dots a_n + 1 \ge a_1 a_2 \dots a_n + 1$, đẳng thức xảy ra chỉ khi $a_i = 1$ hoặc có $a_j = 0$ với $i \ne j$. Do đó:
$$\frac{a_1}{a_2 a_3 \dots a_n + 1} + \frac{a_2}{a_1 a_3 \dots a_n + 1} + \dots + \frac{a_n}{a_1 a_2 \dots a_{n-1} + 1} \le \sum_{i=1}^{n} \frac{a_i}{a_1 a_2 \dots a_n + 1} = \frac{a_1 + a_2 + \dots + a_n}{a_1 a_2 \dots a_n + 1}. \qquad (1)$$
Với $0 \le a, b \le 1$, ta có $0 \le (1 - a)(1 - b)$ và do đó $a + b \le 1 + ab$, với đẳng thức xảy ra chỉ khi $a = 1$ hoặc $b = 1$. Sử dụng bất đẳng thức này ta có:
$$\begin{aligned}
a_1 + a_2 &\le 1 + a_1 a_2 \\
a_3 + a_1 a_2 &\le 1 + a_1 a_2 a_3 \\
&\;\vdots \\
a_n + a_1 a_2 \dots a_{n-1} &\le 1 + a_1 a_2 \dots a_n.
\end{aligned}$$
Cộng theo từng vế các bất đẳng thức trên, chú ý rằng $n \ge 2$ ta nhận được:
$$a_1 + a_2 + \dots + a_n \le (n - 1) + a_1 a_2 \dots a_n \le (n - 1)(1 + a_1 a_2 \dots a_n). \qquad (2)$$
Thay bất đẳng thức (2) vào (1), ta thu được:
$$\frac{a_1}{a_2 a_3 \dots a_n + 1} + \frac{a_2}{a_1 a_3 \dots a_n + 1} + \dots + \frac{a_n}{a_1 a_2 \dots a_{n-1} + 1} \le n - 1.$$
Đẳng thức xảy ra chỉ với $n - 1$ số bằng $1$ và $1$ số bằng $0$ trong $n$ số $a_1, a_2, \dots, a_n$ khi $n > 2$, và trong trường hợp $n = 2$ còn có đẳng thức với $a_1 = a_2 = 1$ (đpcm).

**Nhận xét.** Phần nhiều các bạn gửi bài giải đúng bài toán này, nhưng nhiều bạn quên điều kiện bổ sung khi $n = 2$. Giải đầy đủ nhất là bạn *Tạ Bảo Trung*, 9A, THCS Bạch Liêu, Yên Thành, Nghệ An. — *VŨ ĐÌNH HÒA*

## Bài T3/290
*Xét đa thức biến số thực $F(x, y, z, t) = 9(x^2 y^2 + y^2 z^2 + z^2 t^2 + t^2 x^2) + 6xz(y^2 + t^2) - 6yt(x^2 + z^2) - 4xyzt$.*
a) *Hãy phân tích đa thức $F$ thành tích của hai đa thức bậc hai.*
b) *Tìm giá trị nhỏ nhất của đa thức $F$ khi $xy + zt = 1$.*

**Lời giải.**
a) Hầu hết các bạn đều dễ dàng viết được:
$$F(x, y, z, t) = (3x^2 + 3z^2 + 2xz)(3y^2 + 3t^2 - 2ty).$$
b) Có nhiều cách đánh giá $F(x, y, z, t)$:

*Cách 1:*
$$F(x, y, z, t) = 4\left[(x + z)^2 + \frac{(x - z)^2}{2}\right]\left[\frac{(y + t)^2}{2} + (y - t)^2\right].$$
Áp dụng BĐT Bunhiacôpxki ta có:
$$F(x, y, z, t) \ge 4\left[\frac{(x + z)(y + t)}{\sqrt{2}} + \frac{(x - z)(y - t)}{\sqrt{2}}\right]^2 = 2(xy + xt + yz + zt + xy - xt - zy + zt)^2 = 2(2xy + 2zt)^2 = 8(xy + zt)^2 = 8.$$

*Cách 2:* $F(x, y, z, t) = (3yz + xy - zt - 3xt)^2 + 8(xy + zt)^2 \ge 8$.

Có thể chỉ ra giá trị của $x, y, z, t$ thỏa mãn $xy + zt = 1$ để đẳng thức xảy ra, chẳng hạn $x = 1;\; y = 1;\; z = 0$ và $t = \dfrac{1}{3}$. Do đó giá trị nhỏ nhất của $F(x, y, z, t)$ là $8$.

**Nhận xét.** Nhiều bạn ở Hải Phòng, Nam Định, Thanh Hóa, Vĩnh Phúc, Hòa Bình, Phú Thọ có lời giải tốt. — *LÊ THỐNG NHẤT*

## Bài T4/290
*Gọi $M$ là điểm nằm trên phân giác trong $AD$ của tam giác $ABC$ ($M$ khác $A, D$). Tia $BM$ cắt cạnh $AC$ tại $E$, tia $CM$ cắt cạnh $AB$ tại $F$. Chứng minh rằng nếu $\dfrac{1}{AB^2} + \dfrac{1}{AE^2} = \dfrac{1}{AC^2} + \dfrac{1}{AF^2}$ thì $\triangle ABC$ cân.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/figures/fig-09-t4-290.svg' | relative_url }}" alt="Hình vẽ giải Bài T4/290">
  <figcaption>Hình vẽ Bài T4/290</figcaption>
</figure>

*Cách 1.* Từ $M$ kẻ $MN \parallel AB$ ($N \in AC$) và $MP \parallel AC$ ($P \in AB$). Do $AD$ là đường phân giác nên $APMN$ là hình thoi. Áp dụng định lí Talét có:
$$\frac{MP}{AE} = \frac{BP}{BA}, \quad \text{mà } BP = AB - AP = AB - MP \text{ nên } \frac{MP}{AE} = 1 - \frac{MP}{AB} \implies \frac{1}{AB} + \frac{1}{AE} = \frac{1}{MP}. \qquad (1)$$
Tương tự ta có $\dfrac{1}{AC} + \dfrac{1}{AF} = \dfrac{1}{AN}$ $(2)$. Từ (1) và (2) (với $MP = AN$) có:
$$\frac{1}{AB} + \frac{1}{AE} = \frac{1}{AC} + \frac{1}{AF}. \qquad (3)$$
Theo giả thiết:
$$\frac{1}{AB^2} + \frac{1}{AE^2} = \frac{1}{AC^2} + \frac{1}{AF^2}. \qquad (4)$$
Với các số dương $x, y, z, t$ thỏa mãn $x + y = z + t$ và $x^2 + y^2 = z^2 + t^2$ dễ dàng suy ra $2xy = 2zt$ nên $(x - y)^2 = (z - t)^2$. Áp dụng điều này vào (3), (4) được:
$$\left(\frac{1}{AB} - \frac{1}{AE}\right)^2 = \left(\frac{1}{AC} - \frac{1}{AF}\right)^2. \qquad (5)$$
Nếu $\dfrac{1}{AB} - \dfrac{1}{AE} = \dfrac{1}{AF} - \dfrac{1}{AC} \iff \dfrac{1}{AB} + \dfrac{1}{AC} = \dfrac{1}{AE} + \dfrac{1}{AF}$ nhưng điều này không xảy ra vì $AE < AC$ và $AF < AB$.
Vậy từ (5) có $\dfrac{1}{AB} - \dfrac{1}{AE} = \dfrac{1}{AC} - \dfrac{1}{AF}$ $(6)$. Từ (6) và (3) rút ra $AB = AC$.

*Cách 2.* Áp dụng công thức tính diện tích tam giác $2S(ABC) = AB \cdot AC \cdot \sin A$. Đặt $\sin A = x,\; \sin\dfrac{A}{2} = y$ ta có:
$$AB \cdot AE \cdot x = 2S(ABE) = 2S(ABM) + 2S(AEM) = AM \cdot AB \cdot y + AM \cdot AE \cdot y = AM \cdot y(AB + AE)$$
hay $\dfrac{1}{AB} + \dfrac{1}{AE} = \dfrac{x}{AM \cdot y}$ $(7)$. Tương tự $\dfrac{1}{AC} + \dfrac{1}{AF} = \dfrac{x}{AM \cdot y}$ $(8)$. Từ (7), (8) suy ra (3), lập luận tiếp như cách 1.

**Nhận xét.** Đa số các bạn giải đúng nhưng phải dùng định lí Xêva hoặc Mênêlaut. Các bạn ở Phú Thọ, Hải Phòng, Nam Định có cách giải trực tiếp. — *NGUYỄN VIỆT HẢI*

## Bài T5/290
*Cho tam giác $ABC$ nội tiếp một đường tròn. Đường phân giác trong $AD$ và trung tuyến $AM$ theo thứ tự cắt đường tròn lần nữa tại $P$ và $Q$. Hãy so sánh $DP$ và $MQ$.*

**Lời giải.**
1) Nếu $AB = AC$ dễ thấy $DP = MQ$.
2) Nếu $AB \ne AC$ thì $D, M$ phân biệt. Lấy $I$ đối xứng với $D$ qua $M$ và gọi $K$ là trung điểm $PI$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/figures/fig-09-t5-290.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/290">
  <figcaption>Hình vẽ Bài T5/290</figcaption>
</figure>

Ta có $\widehat{PAB} = \widehat{PAC}$ nên suy ra $PM \perp BC$. Mặt khác:
$$\widehat{MQP} = \frac{1}{2}\text{sđ}\overparen{ABP} = \frac{1}{2}(\text{sđ}\overparen{AB} + \text{sđ}\overparen{CP}) = \widehat{CDP} = \widehat{DIP}.$$
Do đó tứ giác $PMIQ$ nội tiếp. Từ $\widehat{PMI} = 90^\circ$ ta có $\widehat{PQI} = 90^\circ$. Vì thế $PD = PI = MK + KQ \ge MQ$. Nếu $PI = MQ$ thì $MIQP$ là hình chữ nhật tức $PQ \perp PM$. Điều này không xảy ra.

Vậy $DP = MQ$ nếu $AB = AC$; $DP > MQ$ nếu $AB \ne AC$.

**Nhận xét.** Có thể dùng kết quả của bài toán con bướm để chứng minh bài toán này. Các bạn ở Hải Phòng, Nam Định, Nghệ An, Đà Nẵng có lời giải tốt. — *VŨ KIM THỦY*

## Bài T6/290
*Cho số nguyên dương $n$. Tính số các số nguyên dương không lớn hơn $n(n + 1)(n + 2)$ mà không chia hết cho các số $n,\; n + 1,\; n + 2$.*

**Lời giải** *(của bạn Hà Hữu Cao Trình, 11, PTNK Hoàng Văn Thụ, Hòa Bình và Nguyễn Duy Thành, 11 chuyên Lê Khiết, Quảng Ngãi)*.
Kí hiệu $S = \{1, 2, \dots, n(n + 1)(n + 2)\}$, $A_1 = \{k \in S \mid k \vdots n\}$, $A_2 = \{k \in S \mid k \vdots (n + 1)\}$ và $A_3 = \{k \in S \mid k \vdots (n + 2)\}$. Số cần tìm bằng $|S| - |A_1 \cup A_2 \cup A_3|$. Ta có:
$$|A_1 \cup A_2 \cup A_3| = |A_1| + |A_2| + |A_3| - |A_1 \cap A_2| - |A_2 \cap A_3| - |A_3 \cap A_1| + |A_1 \cap A_2 \cap A_3|. \qquad (1)$$
Ta có $|A_1| = (n + 1)(n + 2),\; |A_2| = n(n + 2),\; |A_3| = n(n + 1)$, $|A_1 \cap A_2| = n + 2,\; |A_2 \cap A_3| = n$.

Để tính $|A_1 \cap A_3|$ và $|A_1 \cap A_2 \cap A_3|$ ta xét các trường hợp sau:
1) Nếu $n$ lẻ: khi đó $(n, n + 2) = 1 \implies |A_1 \cap A_3| = n + 1$ và $|A_1 \cap A_2 \cap A_3| = 1$.
2) Nếu $n$ chẵn: khi đó $(n, n + 2) = 2$, suy ra $|A_1 \cap A_3| = 2(n + 1)$ và $|A_1 \cap A_2 \cap A_3| = 2$.

Thay vào công thức (1) ở trên ta tìm được:
$$|S| - |A_1 \cup A_2 \cup A_3| = \begin{cases} n^3 - n & \text{nếu } n \text{ lẻ} \\ n^3 & \text{nếu } n \text{ chẵn}. \end{cases}$$

**Nhận xét.** Nhiều bạn ở Phú Thọ, Đồng Tháp, Bà Rịa – Vũng Tàu, Đồng Nai, Yên Bái, Hải Dương, Vĩnh Phúc, Hà Tây, Hà Nội, Bình Định có lời giải tốt. — *ĐẶNG HÙNG THẮNG*

## Bài T7/290
*Tìm tất cả các số thực $a$ sao cho hệ phương trình sau có nghiệm thực $x, y, z$:*
$$\begin{cases} \sqrt{x - 1} + \sqrt{y - 1} + \sqrt{z - 1} = a - 1 \\ \sqrt{x + 1} + \sqrt{y + 1} + \sqrt{z + 1} = a + 1. \end{cases}$$

**Lời giải.** Điều kiện $x \ge 1, y \ge 1, z \ge 1$. Hệ phương trình trên tương đương với:
$$\begin{cases} (\sqrt{x + 1} + \sqrt{x - 1}) + (\sqrt{y + 1} + \sqrt{y - 1}) + (\sqrt{z + 1} + \sqrt{z - 1}) = 2a \\ (\sqrt{x + 1} - \sqrt{x - 1}) + (\sqrt{y + 1} - \sqrt{y - 1}) + (\sqrt{z + 1} - \sqrt{z - 1}) = 2. \end{cases}$$
Đặt $u = \sqrt{x + 1} + \sqrt{x - 1};\; v = \sqrt{y + 1} + \sqrt{y - 1};\; s = \sqrt{z + 1} + \sqrt{z - 1}$.
Do $x \ge 1, y \ge 1, z \ge 1$ nên $u \ge \sqrt{2},\; v \ge \sqrt{2},\; s \ge \sqrt{2}$. Ngược lại nếu $u \ge \sqrt{2},\; v \ge \sqrt{2},\; s \ge \sqrt{2}$ ta có $\sqrt{x + 1} - \sqrt{x - 1} = \dfrac{2}{u} \implies x = \dfrac{1}{4}\left(u^2 + \dfrac{4}{u^2}\right) \ge 1$, tương tự đối với $y, z$.
Do đó bài toán đưa về: Tìm tất cả các số thực $a$ sao cho hệ sau có nghiệm $u \ge \sqrt{2}, v \ge \sqrt{2}, s \ge \sqrt{2}$:
$$\begin{cases} u + v + s = 2a \\ \dfrac{1}{u} + \dfrac{1}{v} + \dfrac{1}{s} = 1. \end{cases} \qquad (1)$$

*Điều kiện cần:* Theo bất đẳng thức Bunhiacôpxki ta có $2a = (u + v + s)\left(\dfrac{1}{u} + \dfrac{1}{v} + \dfrac{1}{s}\right) \ge 9 \implies a \ge \dfrac{9}{2}$.

*Điều kiện đủ:* Giả sử $a \ge \dfrac{9}{2}$. Lấy $s = 3$ (thỏa mãn $s \ge \sqrt{2}$). Khi đó (1) tương đương với $u + v = 2a - 3$ và $uv = \dfrac{3(2a - 3)}{2}$, tức $u, v = \dfrac{2a - 3 \pm \sqrt{(2a - 3)(2a - 9)}}{2}$.
Đặt $h = 2a - 9 \ge 0 \implies (h + 6 - 2\sqrt{2})^2 > (h + 3)^2 > h(h + 6)$, tức là $(2a - 3) - 2\sqrt{2} > \sqrt{(2a - 3)(2a - 9)} \implies u > \sqrt{2}, v > \sqrt{2}$.

Tóm lại: các số thực $a$ cần tìm là $a \ge \dfrac{9}{2}$.

**Nhận xét.** Tòa soạn nhận được lời giải của 65 bạn, tất cả đều giải đúng. — *NGUYỄN MINH ĐỨC*

## Bài T8/290
*Tìm tất cả các hàm số thực $f(x), g(x)$ thỏa mãn $f(x) - f(y) = \cos(x + y) \cdot g(x - y)$ $(1)$ với mọi số thực $x, y$.*

**Lời giải** *(của đa số các bạn)*.
Thay $y = \dfrac{\pi}{2} - x$ vào (1) ta được $f\left(\dfrac{\pi}{2} - x\right) = f(x)$ $\forall x \in \mathbb{R}$. Cũng từ (1) ta có:
$$f\left(x + \frac{\pi}{2}\right) - f(x) = \cos\left(2x + \frac{\pi}{2}\right) g\left(\frac{\pi}{2}\right) = -\sin 2x \cdot g\left(\frac{\pi}{2}\right), \quad \forall x \in \mathbb{R}.$$
Mặt khác:
$$f\left(x + \frac{\pi}{2}\right) - f(x) = f\left(x + \frac{\pi}{2}\right) - f\left(\frac{\pi}{2} - x\right) = \cos\pi \cdot g(2x) = -g(2x), \quad \forall x \in \mathbb{R}.$$
Suy ra $g(x) = a\sin x$ với $a = g\left(\dfrac{\pi}{2}\right) \in \mathbb{R}$.
Thay $y = 0$ vào (1) ta được $f(x) - f(0) = \cos x \cdot g(x) = \dfrac{1}{2}a\sin 2x$. Vậy $f(x) = \dfrac{a}{2}\sin 2x + b$ với $b = f(0) \in \mathbb{R}$.

Thử lại ta thấy cặp hàm $f(x) = \dfrac{a}{2}\sin 2x + b,\; g(x) = a\sin x$ ($a, b \in \mathbb{R}$ tùy ý) thỏa mãn đề bài.

**Nhận xét.** Hơn 100 bạn gửi bài đến đều có lời giải đúng. — *NGUYỄN VĂN MẬU*

## Bài T9/290
*Cho $\triangle ABC$ nhọn. Gọi $I$ và $r$ là tâm và bán kính đường tròn nội tiếp; $R$ là bán kính đường tròn ngoại tiếp $\triangle ABC$. Chứng minh rằng:*
$$\frac{1}{IA} + \frac{1}{IB} + \frac{1}{IC} \ge \frac{1}{3R} + \frac{4}{3r}. \qquad (*)$$

**Lời giải** *(của Hoàng Ngọc Minh, 11A1, THPT chuyên Hùng Vương, Phú Thọ)*.
Trong tam giác $ABC$ ta có các hệ thức sau:
$$r = IA\sin\frac{A}{2} = IB\sin\frac{B}{2} = IC\sin\frac{C}{2} = 4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \qquad (1)$$
Không mất tính tổng quát, giả sử $A \ge B \ge C$ thì $A \ge \dfrac{\pi}{3}$ $(1')$.
Từ các hệ thức (1) suy ra BĐT $(*)$ tương đương với:
$$\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \ge \frac{4}{3}\left(1 + \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\right) \qquad (**)$$
Biến đổi lượng giác dẫn đến:
$$(**) \iff 4\sin\frac{A}{2}\cos^2\frac{B - C}{4} - 6\sin\frac{\pi - A}{4}\cos\frac{B - C}{4} - 2\sin^2\frac{A}{2} - 5\sin\frac{A}{2} + 4 \le 0.$$
Đặt $\cos\dfrac{B - C}{4} = x$ và xét hàm số:
$$f(x) = 4\sin\frac{A}{2} x^2 - 6\sin\frac{\pi - A}{4} x - 2\sin^2\frac{A}{2} - 5\sin\frac{A}{2} + 4. \qquad (2)$$
Vì $0 \le \dfrac{B - C}{4} < \dfrac{B}{4} < \dfrac{\pi - A}{4} \le \dfrac{\pi}{6}$ nên $1 \ge \cos\dfrac{B - C}{4} > \cos\dfrac{\pi}{6} = \dfrac{\sqrt{3}}{2} > \dfrac{3}{4}$ $(2')$.
Ta có $f'(x) = 8\left(\sin\dfrac{A}{2} x - \dfrac{3}{4}\sin\dfrac{\pi - A}{4}\right)$. Từ $0 < \dfrac{\pi - A}{4} \le \dfrac{A}{2} < \dfrac{\pi}{2}$ suy ra $\sin\dfrac{A}{2} \ge \sin\dfrac{\pi - A}{4}$, nên $f'(x) > 0$ trong $\left(\dfrac{3}{4}, 1\right]$ $(2'')$. Do đó $f(x) \le f(1)$ $(3)$.

Tiếp theo ta chứng minh $f(1) \le 0$. Đặt $t = \dfrac{\pi - A}{4} \in \left(\dfrac{\pi}{8}, \dfrac{\pi}{6}\right]$, ta tính được:
$$f(1) = 3 - 2\cos t\cos 3t - 6\sin t = -(2\sin t - 1)^2(2\sin^2 t + 2\sin t - 1) = -(2\sin t - 1)^2(2\sin t - \cos 2t).$$
Do $\dfrac{\pi}{8} < t \le \dfrac{\pi}{6}$ nên $2\sin t > 2\sin\dfrac{\pi}{8} > 2\sin\dfrac{\pi}{8}\cos\dfrac{\pi}{8} = \sin\dfrac{\pi}{4} = \dfrac{\sqrt{2}}{2} > \cos 2t \implies 2\sin t - \cos 2t > 0$.
Từ đó suy ra $f(1) \le 0$ (đpcm). Đẳng thức xảy ra khi và chỉ khi $t = \dfrac{\pi}{6} \iff A = B = C = \dfrac{\pi}{3}$ ($\triangle ABC$ đều).

**Nhận xét.** Đa số các bạn chuyển về BĐT $(**)$ của Jack Garfunkel (THTT số 287). Các bạn Phạm Văn Trung, Ngô Ngọc Khiêm (Quảng Ngãi) còn chứng minh bổ đề $3(\cos A + \cos B + \cos C) \ge 4(1 + \cos A\cos B\cos C)$ cho tam giác nhọn có các góc $\ge \pi/4$. — *NGUYỄN ĐĂNG PHÁT*

## Bài T10/290
*Xét tứ diện $A_1 A_2 A_3 A_4$. Gọi $r, r_1, r_2, r_3, r_4$ lần lượt là bán kính mặt cầu nội tiếp và mặt cầu bàng tiếp các góc tam diện đỉnh $A_1, A_2, A_3, A_4$ tương ứng. Chứng minh rằng:*
$$\frac{1}{r_1} + \frac{1}{r_2} + \frac{1}{r_3} + \frac{1}{r_4} = \frac{2}{r}.$$

**Lời giải** *(của bạn Võ Duy Phúc, 12T, THPT Cao Lãnh, Đồng Tháp)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/figures/fig-09-t10-290.svg' | relative_url }}" alt="Hình vẽ giải Bài T10/290">
  <figcaption>Hình vẽ Bài T10/290</figcaption>
</figure>

Ta kí hiệu $V(\cdot)$ là thể tích. Gọi $I, I_1, I_2, I_3, I_4$ là tâm mặt cầu nội tiếp và tâm mặt cầu bàng tiếp các góc tam diện đỉnh $A_1, A_2, A_3, A_4$ tương ứng. Gọi $S_1, S_2, S_3, S_4$ là diện tích các mặt đối diện với các đỉnh $A_1, A_2, A_3, A_4$ của tứ diện. Ta có:
$$3V(A_1 A_2 A_3 A_4) = 3V(I A_2 A_3 A_4) + 3V(I A_3 A_4 A_1) + 3V(I A_4 A_1 A_2) + 3V(I A_1 A_2 A_3) = r(S_1 + S_2 + S_3 + S_4). \qquad (1)$$
Mặt khác:
$$3V(A_1 A_2 A_3 A_4) = -3V(I_1 A_2 A_3 A_4) + 3V(I_1 A_3 A_4 A_1) + 3V(I_1 A_4 A_1 A_2) + 3V(I_1 A_1 A_2 A_3) = r_1(-S_1 + S_2 + S_3 + S_4). \qquad (2)$$
Từ (1), (2) suy ra:
$$\frac{r}{r_1} = \frac{-S_1 + S_2 + S_3 + S_4}{S_1 + S_2 + S_3 + S_4}. \qquad (\alpha)$$
Tương tự có các hệ thức $(\beta), (\gamma), (\delta)$ cho $\dfrac{r}{r_2}, \dfrac{r}{r_3}, \dfrac{r}{r_4}$. Cộng theo từng vế bốn đẳng thức $(\alpha), (\beta), (\gamma), (\delta)$ ta có:
$$\frac{r}{r_1} + \frac{r}{r_2} + \frac{r}{r_3} + \frac{r}{r_4} = \frac{2(S_1 + S_2 + S_3 + S_4)}{S_1 + S_2 + S_3 + S_4} = 2 \implies \frac{1}{r_1} + \frac{1}{r_2} + \frac{1}{r_3} + \frac{1}{r_4} = \frac{2}{r}.$$

**Nhận xét.** Đây là sự mở rộng không gian của một kết quả quen thuộc trong tam giác. Nhiều bạn trên toàn quốc giải đúng. — *NGUYỄN MINH HÀ*

## Bài L1/290
*Một máng $ABCI$ nằm trong mặt phẳng thẳng đứng có cấu tạo như hình vẽ: $B$ và $I$ ở trên mặt đất nằm ngang; phần $AB$ có dạng cung tròn tâm $O$, bán kính $OA = OB = R = 2\,\text{m}$, và $OB$ vuông góc với mặt đất tại $B$; $\widehat{AOB} = \alpha = 60^\circ$, tiếp tuyến tại $C$ với phần $BC$ có phương song song với mặt đất; $CI = h = 0{,}4\,\text{m}$ và có phương vuông góc với mặt đất. Hòn bi 2 khối lượng $m_2$ ban đầu nằm yên tại $B$. Hòn bi 1 khối lượng $m_1 = \dfrac{m_2}{2}$ trượt từ $A$ với vận tốc ban đầu $v_0$ theo máng $AB$ tới va chạm đàn hồi xuyên tâm với hòn bi 2. Sau va chạm, $m_1$ giật lùi lại đến vị trí $D$ ở chính giữa $AB$, sau đó trượt xuống đến $B$ rồi dừng lại tại $B$, còn $m_2$ thì đi lên theo máng $BC$, sau đó rời máng tại $C$ với tầm xa lớn nhất bằng $IJ$. Cho biết trên phần $AB$ hệ số ma sát giữa hòn bi và máng là $k$, còn trên phần $BC$ không có ma sát. Hãy tính $v_0$ và $k$. Lấy $g = 10\,\text{m/s}^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/figures/fig-09-l1-290.svg' | relative_url }}" alt="Hình vẽ Bài L1/290">
  <figcaption>Hình vẽ Bài L1/290</figcaption>
</figure>

**Lời giải.** Kí hiệu $v, v_1$ tương ứng là vận tốc của $m_1$ ngay trước và sau khi va chạm với $m_2$; còn $v_2, v_C$ tương ứng là vận tốc của $m_2$ ngay sau va chạm với $m_1$ và khi rời máng. Vì $m_2$ bay ra từ $C$ như vật ném ngang nên $IJ = v_C\sqrt{\dfrac{2h}{g}}$ với $v_C = \sqrt{v_2^2 - 2gh}$ (định luật bảo toàn cơ năng) $\implies IJ = \dfrac{1}{g}\sqrt{2gh(v_2^2 - 2gh)}$. Ta thấy $IJ$ đạt trị số cực đại khi $v_2 = \sqrt{4gh} = 4\,\text{m/s}$.

Áp dụng định luật bảo toàn động lượng và bảo toàn động năng khi $m_1$ va chạm $m_2$:
$$m_1 v = m_1 v_1 + m_2 v_2; \qquad \frac{m_1 v^2}{2} = \frac{m_1 v_1^2}{2} + \frac{m_2 m_2^2}{2} \quad \text{(tức } \frac{m_2 v_2^2}{2}\text{)}.$$
Giải ra ta được $v = 6\,\text{m/s};\; v_1 = -2\,\text{m/s}$, có nghĩa là $m_1$ giật lùi lại. Dễ dàng chứng minh rằng độ lớn của công của lực ma sát khi $m_1$ chuyển động trên cung $AB$ và $BD$ là:
$$A_{AB} = k m_1 g R\sin\alpha \quad (1); \qquad A_{BD} = k m_1 g R\sin\frac{\alpha}{2}. \quad (2)$$
Áp dụng định luật bảo toàn năng lượng ta có:
$$\frac{m_1 v_1^2}{2} = 2A_{BD}; \qquad \frac{m_1 v_0^2}{2} + m_1 g R(1 - \cos\alpha) = \frac{m_1 v^2}{2} + A_{AB}. \qquad (3)$$
Từ (1), (2) và (3), thay số tìm được $k = 0{,}1;\; v_0 = 4{,}4\,\text{m/s}$.

**Nhận xét.** Các em ở Yên Bái, Quảng Ngãi, Bắc Giang, Vĩnh Phúc, Hà Tĩnh có lời giải đúng. — *MAI ANH*

## Bài L2/290
*Một vật dẫn thẳng, mảnh, độ dài $l$, khối lượng $m$ được treo nằm ngang vào giá cách điện nhờ $2$ lò xo giống nhau có độ cứng $K$, trong một từ trường đều có cảm ứng từ $\vec{B}$ hướng theo phương ngang như trên hình vẽ. Đóng khóa $T$, tụ điện có điện dung $C$ (ban đầu đã được tích điện đến hiệu điện thế $U$) phóng điện qua vật dẫn. Sau đó xuất hiện sự dao động của vật dẫn. Tính biên độ dao động của vật dẫn. Giả thiết thời gian phóng điện của tụ điện rất nhỏ so với chu kì dao động của vật dẫn. Bỏ qua khối lượng các lò xo và mọi lực cản vật dẫn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/figures/fig-09-l2-290.svg' | relative_url }}" alt="Hình vẽ Bài L2/290">
  <figcaption>Hình vẽ Bài L2/290</figcaption>
</figure>

**Lời giải.** Khi đóng khóa $T$, tụ điện phóng điện qua vật dẫn, vật dẫn sẽ chịu tác dụng một lực từ có phương thẳng đứng, tức là gây ra sự biến thiên động lượng của vật. Vì thời gian tụ phóng điện rất nhỏ so với chu kì dao động của vật, do đó có thể xem rằng vật dẫn được truyền xung lượng $p = mv$ ở vị trí cân bằng. Áp dụng định luật II Niutơn:
$$\Delta p = f \cdot \Delta t \implies m \cdot \Delta v = I B l \Delta t = B l \Delta q \implies p = mv = \sum \Delta p = \sum B l \Delta q = B l \sum \Delta q = B l q = B l C U$$
với $q = CU$ là toàn bộ điện lượng truyền qua vật dẫn (cũng chính là điện tích ban đầu của tụ điện). Như vậy ở vị trí cân bằng vật được truyền một vận tốc theo phương thẳng đứng là $v = \dfrac{B l C U}{m}$. Dễ dàng chứng minh được vật dẫn sẽ dao động điều hòa. Kí hiệu $A$ là biên độ dao động của vật, áp dụng định luật bảo toàn cơ năng ta có:
$$\frac{mv^2}{2} = \frac{KA^2}{2} \cdot 2 \implies A = \sqrt{\frac{m}{2K}} \cdot v = \frac{B l C U}{\sqrt{2Km}}.$$

**Nhận xét.** Các em ở Bình Thuận, Phú Thọ, Nam Định, Quảng Ngãi, Hà Nội, Hà Tĩnh, Bắc Ninh, Vĩnh Phúc có lời giải gọn và đúng. — *MAI ANH*

> **TIN BUỒN:** Tòa soạn tạp chí Toán học và Tuổi trẻ vô cùng thương tiếc báo tin: **Thạc sĩ Lê Duy Ninh** (sinh ngày 30.4.1965, quê quán Yên Phong, Bắc Ninh, Trưởng Bộ môn Phương pháp giảng dạy Toán, khoa Toán, trường ĐHSP Hà Nội 2) đã mất ngày 18.11.2001 tại Bắc Ninh do tai nạn giao thông. Tòa soạn xin chia buồn cùng gia đình và nhà trường. — *TOÁN HỌC VÀ TUỔI TRẺ*
