---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/196 – Bài T10/196 và L1/196 – L2/196)"
slug: "03-giai-bai-ky-truoc-196"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 200
month: "2"
year: 1994
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/200/03-giai-bai-ky-truoc-196/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Biểu trưng chuyên mục Giải bài kì trước">
</figure>

## Bài T1/196

*Đề bài:* Lúc rời nhà đi, bạn Tùng xem giờ thấy đồng hồ chỉ hơn 1 giờ, và khi đến trường thì thấy hai kim đồng hồ đã đổi vị trí cho nhau (trong thời gian này hai kim không chập với nhau lần nào). Tính thời gian Tùng đi từ nhà đến trường, lúc Tùng rời nhà và lúc Tùng đến trường.

**Lời giải** *(của các bạn Lê Xuân Minh, 7E, Ba Đình, Tx Thanh Hóa và Trần Việt Dũng, 8/2, Chu Văn An, Tp. Đà Nẵng)*:

Giả sử lúc Tùng rời nhà kim giờ ở vị trí $A$, kim phút ở vị trí $B$ (H.1). Hai kim không có vị trí ngược lại vì trong suốt thời gian Tùng đến trường, kim phút không chập với kim giờ. Chia mặt đồng hồ thành 12 vạch chỉ giờ. Kim giờ quay từ $A$ đến $B$ được $y$ vạch và kim phút quay từ $B$ đến $A$ được $x$ vạch. Quãng đường hai kim quay tổng cộng được một vòng nên:

$$x + y = 12 \quad (1)$$

Kim phút quay nhanh gấp 12 lần kim giờ nên:

$$\frac{x}{y} = 12 \quad (2)$$

Từ (1) và (2) ta tính được $y = \dfrac{12}{13}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-05-t1-196-h1.svg' | relative_url }}" alt="Hình 1 — Vị trí kim giờ A và kim phút B trên mặt đồng hồ">
  <figcaption>Hình 1</figcaption>
</figure>

Vậy thời gian Tùng đi từ nhà đến trường là $\dfrac{12}{13}\text{ giờ} \approx 55\text{ phút } 23\text{ giây}$.

Bây giờ ta tính thời điểm kim giờ ở vị trí $A$, kim phút ở vị trí $B$. Gọi vị trí của số 12 trên mặt đồng hồ là $C$, vị trí của số 1 là $D$ (H.2). Gọi $n$ là số vạch từ $C$ đến $A$, $m$ là số vạch từ $C$ đến $B$ thì:

$$m - n = y = \frac{12}{13} \quad (3)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-06-t1-196-h2.svg' | relative_url }}" alt="Hình 2 — Xác định thời điểm rời nhà và đến trường">
  <figcaption>Hình 2</figcaption>
</figure>

Khi kim giờ quay từ $D$ đến $A$ được $n - 1$ vạch thì kim phút quay từ $C$ đến $B$ được $m$ vạch. Kim phút quay nhanh gấp 12 lần kim giờ nên:

$$\frac{m}{n - 1} = 12 \quad (4)$$

Từ (3) và (4) ta có $n = \dfrac{168}{143} = 1\dfrac{25}{143}$, $m = 2\dfrac{14}{143}$. Vậy Tùng rời nhà lúc $1\dfrac{25}{143}\text{ giờ} \approx 1\text{ giờ } 10\text{ phút } 29\text{ giây}$ và đến trường lúc $2\dfrac{14}{143}\text{ giờ} \approx 2\text{ giờ } 5\text{ phút } 52\text{ giây}$.

*Nhận xét (Tổ Nguyên):* Nhiều bạn học sinh lớp 7–8 ở Hà Nội, Thanh Hóa, Vĩnh Phú đã gửi lời giải tốt cho bài toán.

## Bài T2/196

*Đề bài:* Có 5 điểm nằm trong hình vuông có cạnh là $36{,}7$. Chứng minh rằng có thể tìm được trong hình vuông này 1 điểm mà khoảng cách của nó đến 5 điểm kia đều lớn hơn $10$.

**Lời giải:**

Gọi các đỉnh hình vuông là $A, B, C, D$. Nối trung điểm $K$ của $AB$ với trung điểm $I$ của $DC$. Trên đoạn thẳng $KI$ lấy $M$ và $N$ sao cho $KM = NI = 8$. Ta có:

$$MN = KI - KM - NI = 36{,}7 - 16 = 20{,}7$$

và

$$AM = BM = CN = DN = \sqrt{\left(\frac{36{,}7}{2}\right)^2 + 8^2} = \sqrt{336{,}7225 + 64} = \sqrt{400{,}7225} > 20.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-07-t2-196.svg' | relative_url }}" alt="Hình vẽ Bài T2/196 — Chia hình vuông ABCD với 6 tâm hình tròn rời nhau">
  <figcaption>Hình vẽ Bài T2/196</figcaption>
</figure>

Do đó các hình tròn bán kính là $10$ và có tâm lần lượt tại $A, B, C, D, M, N$ không có điểm chung. Với 5 điểm bất kỳ nằm trong hình vuông thì cùng lắm chúng chỉ ở trong 5 hình tròn nói trên. Vậy tồn tại ít nhất 1 hình tròn không chứa điểm nào trong 5 điểm đó. Tâm của hình tròn này hiển nhiên có khoảng cách từ nó đến 5 điểm đều lớn hơn $10$.

*Nhận xét (Lê Thống Nhất):* Hầu hết các lời giải gửi tới tòa soạn đều thiết kế 6 hình tròn bán kính không nhỏ hơn 10, tâm thuộc hình vuông và rời nhau; một số bạn vẽ 5 hình tròn bán kính 10 quanh 5 điểm đã cho và chứng minh chúng không phủ kín hình vuông. Đặc biệt, bạn Nguyễn Phú Quảng (9A – Trưng Nhị – Hà Nội) đã tổng quát bài toán: *"Cho 5 điểm nằm trong hình vuông cạnh $l$ thì luôn tồn tại ít nhất 1 điểm trong hình vuông mà khoảng cách từ đó tới 5 điểm đều lớn hơn $k$, với $k$ thỏa mãn $3k^2 + kl - \dfrac{l^2}{2} < 0$"*. Nhiều bạn ở Hà Nội, Nghệ An, Thanh Hóa, Hải Hưng gửi lời giải tốt.

## Bài T3/196

*Đề bài:* Vòng tròn nội tiếp $(O)$ của $\triangle ABC$ tiếp xúc với các cạnh $AB$ và $BC$ ở các điểm $E$ và $F$. Phân giác của góc $A$ cắt $EF$ ở điểm $K$. Chứng minh rằng $\widehat{CKA} = 90^\circ$.

**Lời giải:**

Đề bài lẽ ra phải là *"phân giác của góc $A$ cắt tia $EF$..."*. Xét các trường hợp sau:

**1) $AC > AB$:**

Ta có $\widehat{BEF} = \widehat{BFE} \Rightarrow \widehat{BEF} = \widehat{BFE} = \dfrac{180^\circ - \widehat{EBF}}{2} = \dfrac{\widehat{BAC} + \widehat{ACB}}{2}$.

Mặt khác $\widehat{EKA} = \widehat{BEF} - \widehat{EAK}$. Suy ra:

$$\widehat{EKA} = \frac{\widehat{BAC} + \widehat{ACB}}{2} - \frac{\widehat{BAC}}{2} = \frac{\widehat{ACB}}{2} = \widehat{OCF}.$$

Do đó tứ giác $OFKC$ nội tiếp được. Vậy $\widehat{CKA} = \widehat{OFC} = 90^\circ$ (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-08-t3-196-th1.svg' | relative_url }}" alt="Hình Bài T3/196 — Trường hợp 1: AC > AB">
  <figcaption>Trường hợp 1 ($AC > AB$)</figcaption>
</figure>

**2) $AC < AB$:** Tương tự như trên ta có $\widehat{BFE} = \dfrac{180^\circ - \widehat{ABC}}{2}$.

Mặt khác $\widehat{KOC} = \widehat{OCA} + \widehat{OAC} = \dfrac{\widehat{BCA} + \widehat{BAC}}{2} = \dfrac{180^\circ - \widehat{ABC}}{2}$.

Tức là $\widehat{BFE} = \widehat{KOC}$. Do đó tứ giác $OKFC$ nội tiếp được. Suy ra $\widehat{CKA} = \widehat{CFO} = 90^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-09-t3-196-th2.svg' | relative_url }}" alt="Hình Bài T3/196 — Trường hợp 2: AC < AB">
  <figcaption>Trường hợp 2 ($AC < AB$)</figcaption>
</figure>

**3) $AB = AC$:** Khi đó $F \equiv K$. Dễ dàng suy ra đpcm. Vậy trong mọi trường hợp ta đều có $\widehat{CKA} = 90^\circ$.

*Nhận xét (Vũ Kim Thủy):* Đa số bạn chỉ xét một trong hai trường hợp $AC > AB$ hoặc $AC < AB$. Bạn Đoàn Định Trung (Trưng Vương, Hà Nội) có lời giải tốt nhất, cùng nhiều bạn ở Hà Tây, Vĩnh Phú, Hải Phòng, Hà Nội, Thanh Hóa, Nghệ An, Thừa Thiên – Huế và Quảng Ngãi giải tương đối tốt.

## Bài T4/196

*Đề bài:* Cho $n$ ($n \ge 2$) dãy số dương phân biệt $A_1, A_2, \ldots, A_n$. Kí hiệu $N_i(x)$ là số các số hạng không vượt quá $x$ của dãy $A_i$; $N_{ij}(x)$ là số các số hạng không vượt quá $x$ của phần giao $A_i \cap A_j$. Biết với $i \in \mathbb{N}: 1 \le i \le n$ và với $x \in \mathbb{Z}^+$ có bất đẳng thức $N_i(x) \ge \dfrac{x}{e}$ với $e = 2{,}71828\ldots$. Chứng minh rằng tồn tại 2 dãy $A_i, A_j$ trong $n$ dãy đã cho thỏa mãn bất đẳng thức:

$$N_{ij}(x) \ge \frac{nx(n-1)}{2\binom{n}{2}e^2}.$$

**Lời giải** *(của Nguyễn Thái Hà, 10M Mari-Quyri, Hà Nội)*:

Ta sẽ chứng minh khẳng định của bài ra là *sai*. Thật vậy, với mỗi $i = 1, 2, \ldots, n$ xây dựng dãy $A_i = \{a_{ij}\}_{j=1}^{\infty}$ như sau:

$$a_{ij} = j + \frac{i}{n} - 1 \quad \forall j \ge 1.$$

Dễ thấy các dãy $A_1, A_2, \ldots, A_n$ là các dãy số dương phân biệt. Hơn nữa, với mỗi $i = 1, 2, \ldots, n$ và với $x \in \mathbb{Z}^+$ thì $N_i(x) = x > \dfrac{x}{e}$. Tuy nhiên, do $A_i \cap A_j = \varnothing\ \forall i \ne j$ (dễ thấy) nên $N_{ij}(x) = 0\ \forall i \ne j$ và $\forall x \in \mathbb{Z}^+$. Và bởi vậy, không tồn tại $A_i, A_j$ để $N_{ij}(x) \ge \dfrac{nx(n-1)}{2\binom{n}{2}e^2}$ (!).

*Nhận xét (Nguyễn Khắc Minh):* Việc để bài toán trên xuất hiện trong mục "Đề ra kì này" là sơ suất đáng tiếc, Tòa soạn thành thực cáo lỗi cùng bạn đọc. Các bạn Lê Anh Cường và Nguyễn Lê Minh (Lam Sơn, Thanh Hóa) đề nghị sửa giả thiết thành $n$ dãy số nguyên dương (hoặc đếm các số nguyên không vượt quá $x$) và sửa kết luận thành $N_{ij}(x) \ge \dfrac{nx(n-e)}{2\binom{n}{2}e^2}$, đồng thời bạn Minh chỉ ra kết luận cũ vẫn sai ít nhất với $n = 2, 3, 4$. Lời giải của Đáp án thực chất chỉ chứng minh được tồn tại $A_i, A_j$ sao cho $N_{ij}(x) \ge \dfrac{nx(n - e^2)}{2\binom{n}{2}e^2}$!

## Bài T5/196

*Đề bài:* Cho $\alpha, \beta, \gamma > 0$; $\alpha + \beta + \gamma \le \pi$. Chứng minh rằng:

$$\sin \alpha + \sin \beta + \sin \gamma + \sin(\alpha + \beta + \gamma) \le \sin(\alpha + \beta) + \sin(\beta + \gamma) + \sin(\gamma + \alpha).$$

**Lời giải** *(của nhiều bạn)*:

Ta xét:

$$\begin{aligned}
S &= \sin(\alpha+\beta) + \sin(\beta+\gamma) + \sin(\gamma+\alpha) - [\sin\alpha + \sin\beta + \sin\gamma + \sin(\alpha+\beta+\gamma)] \\
&= [\sin(\alpha+\beta) - \sin(\alpha+\beta+\gamma)] + [\sin(\beta+\gamma) - \sin\beta] + [\sin(\alpha+\gamma) - \sin\alpha] - \sin\gamma \\
&= 2\sin\frac{\gamma}{2} \left[ -\cos\left(\alpha+\beta+\frac{\gamma}{2}\right) + \cos\left(\beta+\frac{\gamma}{2}\right) + \cos\left(\alpha+\frac{\gamma}{2}\right) - \cos\frac{\gamma}{2} \right] \\
&= 4\sin\frac{\gamma}{2} \left[ \cos\frac{\alpha+\beta+\gamma}{2}\cos\frac{\alpha-\beta}{2} - \cos\frac{\alpha+\beta+\gamma}{2}\cos\frac{\alpha+\beta}{2} \right] \\
&= 4\sin\frac{\gamma}{2}\cos\frac{\alpha+\beta+\gamma}{2} \left( \cos\frac{\alpha-\beta}{2} - \cos\frac{\alpha+\beta}{2} \right) \\
&= 8\sin\frac{\alpha}{2}\sin\frac{\beta}{2}\sin\frac{\gamma}{2}\cos\frac{\alpha+\beta+\gamma}{2}.
\end{aligned}$$

Do $\alpha, \beta, \gamma > 0$ và $\alpha + \beta + \gamma \le \pi$ nên $\sin\dfrac{\alpha}{2} > 0$, $\sin\dfrac{\beta}{2} > 0$, $\sin\dfrac{\gamma}{2} > 0$ và $\cos\dfrac{\alpha+\beta+\gamma}{2} \ge 0$. Suy ra $S \ge 0$. Từ đó dẫn đến bất đẳng thức cần chứng minh.

Đẳng thức xảy ra khi và chỉ khi $\cos\dfrac{\alpha+\beta+\gamma}{2} = 0 \Leftrightarrow \alpha + \beta + \gamma = \pi$.

*Nhận xét (Lê Thống Nhất):* Có 129 lời giải gửi về (19 lời giải mắc sai lầm do nhớ nhầm công thức lượng giác). Một vài bạn dùng đạo hàm xét hàm $f(\alpha) = S$. Bạn Nguyễn Tuấn Hải (11M, Mari Quyri, Hà Nội) chứng minh khẳng định tổng quát cho $n$ góc với điều kiện tương tự. Nhiều bạn học sinh chuyên Toán trên toàn quốc gửi lời giải tốt.

## Bài T6/196

*Đề bài:* Cho hai đa thức bậc bốn $P(x)$ và $Q(x)$ có hệ số hữu tỷ. Chứng minh rằng nếu $P(x)$ và $Q(x)$ có một nghiệm chung vô tỷ và hai nghiệm chung hữu tỷ thì $P(x)$ và $Q(x)$ còn có thêm một nghiệm chung khác nữa.

**Lời giải** *(của đa số các bạn)*:

Giả sử $P(x) = a_4 x^4 + a_3 x^3 + a_2 x^2 + a_1 x + a_0$ ($a_4 \ne 0; a_i \in \mathbb{Q}$) và $Q(x) = b_4 x^4 + b_3 x^3 + b_2 x^2 + b_1 x + b_0$ ($b_4 \ne 0; b_j \in \mathbb{Q}$).

Gọi nghiệm chung vô tỷ là $\alpha_1$ và hai nghiệm chung hữu tỷ là $\alpha_2, \alpha_3$. $P(x)$ có thêm một nghiệm khác nữa là $\alpha$ và $Q(x)$ cũng có thêm một nghiệm khác nữa là $\beta$. Theo định lý Viét thì:

$$\alpha_1 + \alpha_2 + \alpha_3 + \alpha = -\frac{a_3}{a_4} \in \mathbb{Q} \quad (1)$$

$$\alpha_1\alpha_2 + \alpha_1\alpha_3 + \alpha_1\alpha + \alpha_2\alpha_3 + \alpha_2\alpha + \alpha_3\alpha = \frac{a_2}{a_4} \in \mathbb{Q} \quad (2)$$

Từ (1) suy ra $\alpha_1 + \alpha \in \mathbb{Q}$. Do vậy, từ (2) suy ra:

$$\alpha_2\alpha_3 + \alpha_2(\alpha_1+\alpha) + \alpha_3(\alpha_1+\alpha) + \alpha_1\alpha \in \mathbb{Q} \Leftrightarrow \alpha_1\alpha \in \mathbb{Q}.$$

Cùng lập luận như vậy, ta có $\alpha_1 + \beta \in \mathbb{Q}$ và $\alpha_1\beta \in \mathbb{Q}$. Suy ra:

$$\alpha - \beta = (\alpha_1 + \alpha) - (\alpha_1 + \beta) \in \mathbb{Q}, \quad \alpha_1(\alpha - \beta) = \alpha_1\alpha - \alpha_1\beta \in \mathbb{Q}.$$

Từ hai hệ thức này, suy ra $\alpha - \beta = 0$ (do $\alpha_1$ vô tỷ).

*Nhận xét (Nguyễn Văn Mậu):* Đông đảo bạn đọc giải đúng, một số bạn mở rộng cho đa thức bậc tùy ý hệ số hữu tỷ. Bạn Nguyễn Lê Minh còn đưa ra cách giải ngắn dựa trên nhận xét: đa thức $b_4 P(x) - a_4 Q(x)$ có bậc $\le 3$ nhưng có 2 nghiệm hữu tỷ và 1 nghiệm vô tỷ (nên có ít nhất 4 nghiệm hoặc đồng nhất bằng $0$ theo định lí Viét), suy ra $P(x) = \dfrac{a_4}{b_4} Q(x)$.

## Bài T7/196

*Đề bài:* Tìm tất cả các đa thức $P(x)$ với hệ số thực thỏa mãn điều kiện:

$$P(x) + P(1) = \frac{1}{2}[P(x+1) + P(x-1)] \quad \forall x.$$

**Lời giải** *(của đa số các bạn)*:

Đặt $P(1) = a$ và xét đa thức $Q(x) = P(x) - ax^2$. Khi đó $Q(1) = 0$ và $P(x) = Q(x) + ax^2$. Thay vào điều kiện bài toán, ta được:

$$Q(x) + ax^2 + Q(1) + a = \frac{1}{2}\left[Q(x+1) + a(x+1)^2 + Q(x-1) + a(x-1)^2\right] \quad \forall x$$

$$\Leftrightarrow Q(x) = \frac{1}{2}[Q(x+1) + Q(x-1)] \quad \forall x$$

$$\Leftrightarrow Q(x) - Q(x-1) = Q(x+1) - Q(x) \quad \forall x$$

$$\Leftrightarrow Q(x) - Q(x-1) = b \quad (b \text{ hằng số}) \ \forall x \quad (1)$$

Đặt $Q(x) = bx + R(x)$ thì từ (1) ta thu được:

$$bx + R(x) - b(x-1) - R(x-1) = b \Leftrightarrow R(x) = R(x-1) \ \forall x \Leftrightarrow R(x) = c \ (c \text{ hằng số}).$$

Vì $Q(1) = 0$ nên $c = -b$. Vậy $P(x) = ax^2 + bx - b$ (2). Thử lại, mọi đa thức dạng (2) đều thỏa mãn.

*Nhận xét (Nguyễn Văn Mậu):* Hầu hết các bạn gửi lời giải đều đúng; một số bạn giải bằng phương pháp nội suy hoặc phương pháp hệ số bất định.

## Bài T8/196

*Đề bài:* Trên mặt phẳng cho tập hợp $M$ gồm $n$ điểm, với mỗi điểm thuộc $M$ tồn tại đúng hai điểm thuộc $M$ có khoảng cách đến nó bằng $1$, hơn nữa, khoảng cách giữa hai điểm bất kì của $M$ không vượt quá $1$. Chứng minh rằng $n$ là số lẻ.

**Lời giải** *(Theo Hà Thanh Hải, 12T Lam Sơn, Thanh Hóa)*:

Xét hai đoạn thẳng $AB, CD$ độ dài $1$ ($A, B, C, D \in M$). Giả sử hai đoạn này không có chung đầu mút, ta sẽ chứng minh chúng cắt nhau tại điểm trong của mỗi đoạn. Thật vậy, giả sử ngược lại xảy ra:

i) *Trường hợp 1:* $A, B, C, D$ là 4 đỉnh của một tứ giác lồi. Khi đó $AC + BD > AB + CD = 2$. Suy ra hoặc $AC > 1$ hoặc $BD > 1$, mâu thuẫn với giả thiết bài toán.

ii) *Trường hợp 2:* $A, B, C, D$ không phải là 4 đỉnh của một tứ giác lồi. Khi đó sẽ có một điểm, chẳng hạn $D$ bị chứa bởi $\triangle ABC$. Hiển nhiên $D \notin [CB]$, $D \notin [AC]$. Do đó $\widehat{BDC} + \widehat{ADC} \ge 180^\circ \Rightarrow$ hoặc $\widehat{BDC} \ge 90^\circ$ hoặc $\widehat{ADC} \ge 90^\circ$, và bởi vậy hoặc $BC > CD = 1$ hoặc $AC > CD = 1$, mâu thuẫn với giả thiết.

Vậy hai đoạn thẳng độ dài $1$ có các đầu mút thuộc $M$ phải hoặc có chung một đầu mút hoặc cắt nhau tại điểm trong của mỗi đoạn (1).

Kí hiệu tất cả các điểm của tập $M$ là $A_1, A_2, \ldots, A_n$. Nối tất cả các cặp điểm $A_i, A_j$ mà $A_iA_j = 1$. Xét đường gấp khúc đơn $(K)$ có độ dài lớn nhất và không mất tổng quát, giả sử là $A_1 A_2 \ldots A_k$. Dễ thấy phải có $A_k A_1 = 1$, và $k \ge 3$.

Ta sẽ chứng minh $k$ lẻ (2). Thật vậy, nếu $k = 3$ thì điều cần chứng minh hiển nhiên đúng. Xét $k > 3$. Khi đó, từ (1) và $A_1 A_k = 1$ suy ra tất cả các đỉnh $A_i$ của $(K)$ với $i$ lẻ lớn hơn $3$ phải nằm trong cùng một nửa mặt phẳng mở có bờ là đường thẳng $A_1 A_k$, còn tất cả các đỉnh $A_i$ của $(K)$ với $i$ chẵn phải nằm trong cùng một nửa mặt phẳng (mở) đối của nửa mặt phẳng nói trên. Hơn nữa, do $[A_{k-1}A_k]$ phải cắt $[A_1A_2]$ nên $A_2$ và $A_{k-1}$ không thể nằm khác phía đối với $A_1A_k$. Từ đó $k - 1$ chẵn và suy ra $k$ lẻ (2).

Bây giờ ta sẽ chứng minh $k = n$. Thật vậy, giả sử ngược lại $k < n$. Khi đó phải tồn tại $A_p, A_q \in M$ mà $A_p, A_q \notin (K)$ và $A_p A_q = 1$. Do (1) nên tất cả các đỉnh $A_i$ của $(K)$ với $i$ lẻ phải nằm trong cùng một nửa mặt phẳng mở có bờ là đường thẳng $A_p A_q$; còn tất cả các đỉnh $A_i$ của $(K)$ với $i$ chẵn phải nằm trong nửa mặt phẳng (mở) đối của nửa mặt phẳng vừa nêu. Hơn nữa do $[A_1A_k]$ phải cắt $[A_pA_q]$ nên $A_1$ và $A_k$ phải nằm khác phía đối với $A_pA_q$. Từ đó suy ra $k$ chẵn, mâu thuẫn với (2). Vậy $k = n$ và do (2) nên $n$ lẻ (đpcm).

*Nhận xét (Nguyễn Khắc Minh):* Trong tất cả các lời giải gửi tới Tòa soạn chỉ có ba lời giải đúng, là của các bạn Hà Thanh Hải (12T Lam Sơn), Hoàng Văn Long (12A PTCT ĐHSP Vinh) và Nguyễn Quang Huy (12T Phan Bội Châu, Nghệ An).

## Bài T9/196

*Đề bài:* Cho tam giác $ABC$ và $M$ là điểm nằm trong tam giác. Kí hiệu $x, y, z$ lần lượt là $MA, MB, MC$ và $p, q, r$ lần lượt là khoảng cách từ $M$ đến $BC, CA, AB$. Chứng minh:

a) $xyz \ge (p + q)(q + r)(r + p)$;

b) $x^2 y^2 z^2 \ge (px + qy)(qy + rz)(rz + px)$.

**Lời giải** *(Dựa theo Trần Quang Huy – 11 chuyên Toán Vĩnh Phú)*:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-10-t9-196.svg' | relative_url }}" alt="Hình Bài T9/196 — Điểm M trong tam giác ABC với các góc M1..M6">
  <figcaption>Hình vẽ Bài T9/196</figcaption>
</figure>

a) Ta có:

$$(p + q)(q + r)(r + p) = z(\cos M_4 + \cos M_3) \cdot x(\cos M_2 + \cos M_1) \cdot y(\cos M_6 + \cos M_5)$$

$$\le xyz \left(\frac{\sum_{i=1}^{6}\cos M_i}{3}\right)^3 \quad (\text{bđt Cô-si})$$

$$\le xyz \left(\frac{1}{3} \cdot 6 \cos\frac{M_1 + M_2 + \cdots + M_6}{6}\right)^3 = xyz$$

(vì hàm $\cos x$ lõm trên $\left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ và $\sum_{i=1}^6 M_i = 2\pi \Rightarrow \cos\dfrac{\pi}{3} = \dfrac{1}{2}$).

b) Đpcm $\Leftrightarrow \left(\dfrac{p}{y} + \dfrac{q}{x}\right)\left(\dfrac{q}{z} + \dfrac{r}{y}\right)\left(\dfrac{r}{x} + \dfrac{p}{z}\right) \le 1$

$$\Leftrightarrow (\cos M_5 + \cos M_2)(\cos M_3 + \cos M_6)(\cos M_1 + \cos M_4) \le 1.$$

Áp dụng tương tự câu a):

$$\text{VT} \le \left(\frac{\sum_{i=1}^{6}\cos M_i}{3}\right)^3 \le \left(\frac{1}{3}\cdot 6\cos\frac{M_1 + M_2 + \cdots + M_6}{6}\right)^3 = 1.$$

Dấu "=" xảy ra khi $\triangle ABC$ đều (và $M$ là tâm tam giác).

*Nhận xét (Đặng Viễn):* Có 108 bạn giải, tất cả đều giải đúng. Các bạn Trần Quang Huy, Nguyễn Hoàng Công, Lê Thanh Tùng, Lê Nguyên Chất có lời giải tốt.

## Bài T10/196

*Đề bài:* Cho tứ diện vuông $OABC$ ($OA, OB, OC$ vuông góc với nhau từng đôi một); $OA = a$; $OB = b$; $OC = c$. Gọi $M, N, P$ lần lượt là trung điểm của $AB, BC, CA$. Chứng minh rằng trong tứ diện $OMNP$ nếu nhị diện cạnh $OM$ vuông thì ta có:

$$\frac{1}{c^2} = \frac{1}{a^2} + \frac{1}{b^2}.$$

**Lời giải** *(Dựa theo Nguyễn Thái Hà – 10M PTNK Marie Curie Hà Nội)*:

Ta chứng minh bài toán tổng quát hơn:

$$\frac{1}{c^2} = \left(\frac{1}{a^2} + \frac{1}{b^2}\right) \tan^2 \frac{\alpha}{2}$$

($\alpha$ là góc nhị diện cạnh $OM$ có chứa đoạn $OC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-11-t10-196.svg' | relative_url }}" alt="Hình Bài T10/196 — Tứ diện vuông OABC và tứ diện trung điểm OMNP">
  <figcaption>Hình vẽ Bài T10/196</figcaption>
</figure>

Gọi $A', B'$ là trung điểm tương ứng của $OA, OB$, ta có $A'P \parallel \dfrac{OC}{2}$, $A'M \parallel \dfrac{OB}{2}$, $OA'MB'$ là hình chữ nhật; $PA', NB' \perp (OAB)$ (vì chúng $\parallel OC$ mà $OC \perp (OAB)$ do $\perp OA, OB$).

Hạ $A'H, B'K \perp OM$ (1), ta có $PH, NK \perp OM$ (2) (định lí 3 đường vuông góc). Mà $NB' = PA' \left(= \dfrac{c}{2}\right)$; $B'K = A'H$ (đối xứng qua tâm hình chữ nhật $OA'MB'$) nên hai tam giác vuông $NB'K, PA'H$ bằng nhau, hay $\widehat{NKB'} = \widehat{PHA'}$. Kết hợp với (1), (2) ta có các nhị diện cạnh $OM$ lần lượt chứa $NB', PA'$ bằng nhau, suy ra mỗi nhị diện này bằng $\dfrac{180^\circ - \alpha}{2} = 90^\circ - \dfrac{\alpha}{2}$.

Ta có:

$$A'P^2 = A'H^2 \cdot \tan^2\left(90^\circ - \frac{\alpha}{2}\right) = \frac{A'H^2}{\tan^2\frac{\alpha}{2}} \quad (3)$$

Hơn nữa, trong tam giác vuông $A'OM$ ($\widehat{A'} = 90^\circ$), ta lại có:

$$\frac{1}{A'H^2} = \frac{1}{A'O^2} + \frac{1}{A'M^2} \quad (4)$$

Từ (3) và (4) thay $A'P = \dfrac{c}{2}$, $A'O = \dfrac{a}{2}$, $A'M = \dfrac{b}{2}$, ta có công thức nêu trên. Với $\alpha = 90^\circ$, ta có đpcm.

*Nhận xét (Đặng Viễn):* Lời giải trên còn dùng được cho bài toán đảo. Có 96 bạn giải, tất cả đều đúng (tiêu biểu: Nguyễn Thái Hà, Đinh Thành Trung, Nguyễn Xuân Thắng, Phạm Đào Lâm, Nguyễn Văn Hòa).

## Bài L1/196

*Đề bài:* Hai vật được ném đi đồng thời từ cùng một điểm: vật thứ nhất được ném lên nghiêng một góc $\alpha = 60^\circ$ so với phương nằm ngang, vật thứ hai được ném lên nghiêng một góc $\beta = 30^\circ$ so với phương nằm ngang, nhưng về hướng ngược lại so với vật thứ nhất. Vận tốc ném của cả hai vật là bằng nhau và $v = 1{,}414\text{ m/s}$. Tính khoảng cách giữa hai vật sau $1{,}8\text{ s}$. Bỏ qua sức cản của không khí.

**Lời giải:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-12-l1-196.svg' | relative_url }}" alt="Hình Bài L1/196 — Hai vật ném xiên ngược hướng với góc alpha = 60 độ và beta = 30 độ">
  <figcaption>Hình vẽ Bài L1/196</figcaption>
</figure>

Phương trình chuyển động của các vật là:

$$\begin{cases} x_1 = v\cos\alpha \cdot t \\ y_1 = v\sin\alpha \cdot t - \frac{1}{2}gt^2 \end{cases} \quad \text{và} \quad \begin{cases} x_2 = -v\cos\beta \cdot t \\ y_2 = v\sin\beta \cdot t - \frac{1}{2}gt^2 \end{cases}$$

Ta thấy rằng $y_1 = 0$ khi $t_1 = \dfrac{2v\sin\alpha}{g}$, và $y_2 = 0$ khi $t_2 = \dfrac{2v\sin\beta}{g}$. Vì $t_2 < t_1 < 1{,}8\text{ (s)}$ nên sẽ có hai trường hợp:

- Nếu sau $1{,}8\text{ s}$ hai vật chưa rơi xuống tới đất (muốn vậy điểm ném $O$ phải ở cách mặt đất một khoảng tối thiểu trên $15\text{ m}$, tính theo công thức $h_{\min} = \dfrac{1}{2}gt^2 - v\sin\beta \cdot t$ với $t = 1{,}8\text{ s}$) thì sau $t = 1{,}8\text{ s}$ vật thứ nhất ở điểm $A$, vật thứ hai ở điểm $B$ với khoảng cách hai vật là:

$$l = AB = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2} = vt\sqrt{2\big(1 + \cos(\alpha + \beta)\big)} = vt\sqrt{2} \approx 3{,}6\text{ m}$$

(lấy $v = 1{,}414 \approx \sqrt{2}\text{ m/s}$).

- Nếu sau $1{,}8\text{ s}$ một trong hai vật (vật 2) hoặc cả hai vật đều đã rơi xuống đất (nghĩa là điểm ném $O$ cách mặt đất một khoảng nhỏ hơn $15\text{ m}$), thì tùy vị trí của điểm ném $O$ mà khoảng cách hai vật sẽ khác nhau. Nếu giả thiết điểm $O$ ngay trên mặt đất, thì khoảng cách 2 vật bằng:

$$v\cos\alpha \cdot t_1 + v\cos\beta \cdot t_2 \approx \frac{\sqrt{3}}{5}\text{ m}.$$

*Nhận xét (Mai Tùng):* Có 105 bài giải gửi đến, hầu hết chỉ xét trường hợp đầu tiên; chỉ có em Trần Văn Giang (10A7, PTTH Lê Hồng Phong, Nam Định) xét thêm trường hợp $O$ ngay trên mặt đất.

## Bài L2/196

*Đề bài:* Cho mạch điện có sơ đồ như hình vẽ. Cho biết $R = 1\text{ k}\Omega$ và hai vôn kế giống nhau. Vôn kế $V_1$ chỉ $11\text{ V}$ và vôn kế $V_2$ chỉ $1\text{ V}$. Tính $U_{CD}$ và điện trở vôn kế.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-13-l2-196.svg' | relative_url }}" alt="Hình Bài L2/196 — Mạch điện cầu điện trở R và hai vôn kế V1, V2">
  <figcaption>Hình vẽ Bài L2/196</figcaption>
</figure>

**Lời giải:**

Ta nhận xét cường độ dòng điện qua $AC$ bằng cường độ dòng điện qua $DB$, do đó $U_{AC} = U_{DB}$. Từ hệ thức $U_{AB} = U_{AC} + U_{CD} + U_{DB} = 2U_{AC} + U_{CD}$ suy ra:

$$I_{AC} = I_{DB} = \frac{U_{AB} - U_{CD}}{2R} = \frac{11 - U_{CD}}{2R} \quad (1)$$

Ta lại có $U_{CD} = U_{CM} + U_{MN} + U_{ND} = 2U_{CM} + U_{MN}$ (vì $U_{CM} = U_{ND}$), từ đó:

$$I_{CM} = \frac{U_{CM}}{R} = \frac{U_{CD} - U_{MN}}{2R} = \frac{U_{CD} - 1}{2R} \quad (2)$$

Tại nút $C$: $I_{AC} = I_{CD} + I_{CM}$ (3). Biết $I_{CD} = \dfrac{U_{CD}}{R}$, từ (1), (2) và (3) suy ra:

$$\frac{11 - U_{CD}}{2R} = \frac{U_{CD}}{R} + \frac{U_{CD} - 1}{2R} \Rightarrow U_{CD} = 3\text{ V}$$

và do đó $I_{CM} = \dfrac{1}{R}$. Mặt khác $I_{MN} = I_{CM} = \dfrac{U_{MN}}{R_V} = \dfrac{1}{R_V}$. Từ đó $R_V = R = 1\text{ k}\Omega$.

*Nhận xét (Mai Oanh):* Có 88 em gửi bài giải, trong đó 80 em có đáp số đúng, với nhiều lời giải tốt từ các trường chuyên Hà Nội, Nghệ An, Nam Định, Thái Bình, Thanh Hóa, Vĩnh Phú, Hải Hưng.
