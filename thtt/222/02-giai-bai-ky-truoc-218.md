---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/218 – Bài T10/218 và L1/218 – L2/218)"
slug: "02-giai-bai-ky-truoc-218"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 222
month: "12"
year: 1995
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/222/02-giai-bai-ky-truoc-218/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 222">
</figure>

## Bài T1/218

**Đề bài.** Hãy tìm số chính phương lớn nhất có chữ số cuối khác không sao cho sau khi xóa bỏ hai chữ số cuối thì thu được một số chính phương.

**Lời giải** *(của đa số các bạn)*. Gọi số chính phương phải tìm là $n^2$. Ta có $n^2 = 100a + \overline{bc}$.

Theo bài ra $100a$ là số chính phương, do đó $a = k^2$. Ta có:
$$n^2 > 100k^2 \Rightarrow n \ge 10k + 1 \Rightarrow \overline{bc} = n^2 - 100k^2 \ge (10k + 1)^2 - 100k^2 = 20k + 1.$$

Vì $\overline{bc} < 100 \Rightarrow 20k + 1 < 100 \Rightarrow k \le 4$.

Do đó $n^2 = 100k^2 + \overline{bc} < 1600 + 99 = 1699$. Nhận thấy $42^2 = 1764$, $41^2 = 1681$. Số $1681$ thỏa mãn điều kiện đầu bài. Vậy đó là số cần tìm.

**Nhận xét.** Rất đông các bạn tham gia giải bài này và đều giải đúng. Không có gì khó khăn trong việc tìm *tất cả* các số chính phương thỏa mãn điều kiện bài toán: đó là các số $\{121, 144, 169, 196, 441, 484, 961, 1681\}$; đáng tiếc chưa có bạn nào đào sâu bài toán theo hướng này. Tòa soạn ghi nhận nhiều lời giải tốt của các bạn học sinh THCS đến từ Hà Nội, Nam Hà, Quảng Ngãi, Hà Bắc, TP Hồ Chí Minh, Thanh Hóa, Bắc Thái, Đồng Nai, Đắk Lắk.

*Đặng Hùng Thắng*

---

## Bài T2/218

**Đề bài.** Cho hai số $x, y$ thỏa mãn đẳng thức:
$$2x^2 + \frac{1}{x^2} + \frac{y^2}{4} = 4. \tag{1}$$
Xác định $x, y$ để tích $xy$ đạt giá trị nhỏ nhất.

**Lời giải.** Từ chỗ $x, y$ thỏa mãn $(1)$ suy ra $x \ne 0$ và:
$$(1) \iff \left(x^2 + \frac{1}{x^2} - 2\right) + \left(x^2 + \frac{y^2}{4} + xy\right) - 2 = xy$$
$$\iff \left(x - \frac{1}{x}\right)^2 + \left(x + \frac{y}{2}\right)^2 - 2 = xy. \tag{2}$$

Từ $(2)$ ta thấy tích $xy$ đạt giá trị nhỏ nhất là $-2$ khi và chỉ khi:
$$x - \frac{1}{x} = 0 \quad \text{và} \quad x + \frac{y}{2} = 0.$$

Từ đó ta có $(x, y) = (1, -2)$ hoặc $(x, y) = (-1, 2)$ thì tích $xy$ đạt giá trị nhỏ nhất bằng $-2$.

**Nhận xét.** Rất nhiều bạn lớp 7, lớp 8, lớp 9 trên cả nước (hơn 25 tỉnh, thành phố từ Yên Bái, Bắc Thái, Hà Nội, Hải Phòng đến TP Hồ Chí Minh, Vĩnh Long, Trà Vinh, Minh Hải) đã giải tốt bài này theo cách trên.

*Tổ Nguyên*

---

## Bài T3/218

**Đề bài.** Giải phương trình:
$$x^2 + \left(\frac{x}{x + 1}\right)^2 = 1.$$

**Lời giải.** Điều kiện: $x \ne -1$. Phương trình đang xét tương đương với:
$$\left(x - \frac{x}{x + 1}\right)^2 + \frac{2x^2}{x + 1} - 1 = 0 \iff \left(\frac{x^2}{x + 1}\right)^2 + \frac{2x^2}{x + 1} - 1 = 0$$
$$\iff \left(\frac{x^2}{x + 1} + 1\right)^2 = 2 \iff \left[\begin{aligned} \frac{x^2}{x + 1} + 1 &= \sqrt{2} \qquad (1) \\ \frac{x^2}{x + 1} + 1 &= -\sqrt{2}. \qquad (2) \end{aligned}\right.$$

Giải ra $(2)$ vô nghiệm vì có biệt thức âm. Vậy phương trình có hai nghiệm là nghiệm của $(1)$, đó là:
$$x_1 = \frac{\sqrt{2} - 1 - \sqrt{2\sqrt{2} - 1}}{2}; \qquad x_2 = \frac{\sqrt{2} - 1 + \sqrt{2\sqrt{2} - 1}}{2}.$$

**Nhận xét.** Có $178$ bài giải gửi về, trong đó chỉ có $2$ bài giải sai (kết luận phương trình vô nghiệm), còn lại đều giải đúng; nhiều lời giải tốt đến từ Quảng Ngãi, Hải Phòng, Hà Nội, Hải Hưng, Nghệ An, Quảng Bình.

*Đặng Viễn*

---

## Bài T4/218

**Đề bài.** Cho tam giác $ABC$ với $AC > AB$. Gọi $M$ là trung điểm của $BC$. Trên cạnh $BC$ lấy điểm $D$ sao cho $\widehat{BAD} = \widehat{CAM}$. Trên tia $AM$ lấy điểm $N$ sao cho $\widehat{ABN} = \widehat{ACB}$. Gọi $O$ là giao điểm của $AD$ với $BN$, từ $N$ kẻ $NK \parallel OM$ cắt $BC$ tại điểm $K$. So sánh $BD$ với $CK$.

**Lời giải.** Từ các giả thiết về góc bằng nhau suy ra các cặp tam giác đồng dạng (g.g) sau đây: $\triangle OAB \sim \triangle MAC$ và $\triangle ABN \sim \triangle ACD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-04-t4-218.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/218">
  <figcaption>Hình vẽ Bài T4/218</figcaption>
</figure>

Từ đó ta có các tỉ lệ thức:
$$\frac{BO}{MC} = \frac{AB}{AC} = \frac{BN}{CD}.$$

Mà $OM \parallel NK$ nên $\dfrac{BO}{BM} = \dfrac{BN}{BK}$. Hơn nữa $BM = MC$ nên ta có:
$$\frac{BN}{CD} = \frac{BN}{BK} \Rightarrow CD = BK.$$

Từ đó ta có $BD = CK$.

**Nhận xét.** Có $223$ bài giải gửi về, tất cả đều giải đúng; tòa soạn biểu dương nhiều lời giải tốt từ Nam Định, Nghệ An, Thanh Hóa, Minh Hải, TP Hồ Chí Minh, Khánh Hòa, Đồng Nai, Huế, Hải Phòng.

*Đặng Viễn*

---

## Bài T5/218

**Đề bài.** Cho nửa đường tròn đường kính $AB$, trên đó có điểm $C$. Hạ đường cao $CH$ của tam giác $ABC$. Gọi $O_1, O_2$ lần lượt là tâm các đường tròn nội tiếp các tam giác $ACH, BCH$. Tìm vị trí của $C$ để $O_1O_2$ đạt độ dài lớn nhất.

**Lời giải.**

*Cách 1:* Gọi $r$ là bán kính đường tròn nội tiếp (tâm $O$) của $\triangle ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-05-t5-218-c1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài T5/218">
  <figcaption>Hình vẽ Cách 1 — Bài T5/218</figcaption>
</figure>

Dễ dàng chứng minh được $\triangle ABC \sim \triangle ACH \sim \triangle CBH$, suy ra:
$$\frac{r_1}{r} = \frac{CH}{CB}, \qquad \frac{r_2}{r} = \frac{CH}{AC}.$$

Do đó:
$$\frac{r_1^2 + r_2^2}{r^2} = CH^2 \left(\frac{1}{CB^2} + \frac{1}{AC^2}\right) = \frac{CH^2(AC^2 + CB^2)}{CB^2 \cdot AC^2} = \left(\frac{CH \cdot AB}{CB \cdot AC}\right)^2 = 1.$$

Suy ra:
$$r^2 = r_1^2 + r_2^2. \tag{1}$$

Mặt khác $\triangle O_1O_2H$ vuông tại $H$ (bạn đọc tự chứng minh) nên:
$$O_1O_2^2 = O_1H^2 + O_2H^2 = 2r_1^2 + 2r_2^2 = 2r^2. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $O_1O_2$ lớn nhất khi và chỉ khi $r$ lớn nhất.

Xét $\triangle OAB$ ta có $\widehat{AOB} = 180^\circ - (\widehat{A_2} + \widehat{B_2}) = 135^\circ$. Vậy $O$ thuộc cung chứa góc $135^\circ$ dựng trên đoạn $AB$ thuộc nửa mặt phẳng bờ $AB$ cùng phía với nửa đường tròn đã cho. Dễ thấy khi $O$ là điểm chính giữa cung đó thì $r$ lớn nhất. Lúc đó $C$ là điểm chính giữa của nửa đường tròn đường kính $AB$.

*Cách 2 (Hướng dẫn):* Chứng minh $AC = AN$, suy ra $O$ là trực tâm $\triangle CO_1O_2 \Rightarrow CO \perp O_1O_2$. Từ đó suy ra $\triangle COK = \triangle O_1O_2K \Rightarrow CO = O_1O_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-06-t5-218-c2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài T5/218">
  <figcaption>Hình vẽ Cách 2 — Bài T5/218</figcaption>
</figure>

Mặt khác $SO = SA = SB$. Từ đó suy ra $CO$ lớn nhất khi và chỉ khi $CS$ lớn nhất, tức $C$ là điểm ở chính giữa nửa đường tròn đường kính $AB$.

**Nhận xét.** Tòa soạn biểu dương nhiều học sinh THCS có lời giải tốt từ Hải Phòng, Vĩnh Phú, Hà Nội, Nam Hà, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, TP Hồ Chí Minh và Tây Ninh.

*Vũ Kim Thủy*

---

## Bài T6/218

**Đề bài.** Giải phương trình:
$$2\cos(x - 45^\circ) - \cos(x - 45^\circ)\sin 2x - 3\sin 2x + 4 = 0. \tag{1}$$

**Lời giải** *(của đa số các bạn)*. Ta biến đổi phương trình $(1)$:
$$(1) \iff \cos(x - 45^\circ)(2 - \sin 2x) + 3(2 - \sin 2x) - 2 = 0$$
$$\iff (2 - \sin 2x)\bigl[3 + \cos(x - 45^\circ)\bigr] = 2. \tag{2}$$

Mà $2 - \sin 2x \ge 2 - 1 = 1$ và $3 + \cos(x - 45^\circ) \ge 3 - 1 = 2$. Vậy $(2 - \sin 2x)\bigl[3 + \cos(x - 45^\circ)\bigr] \ge 2$, $\forall x$. Suy ra:
$$(2) \iff \begin{cases} \sin 2x = 1 \\ \cos(x - 45^\circ) = -1 \end{cases} \iff \begin{cases} \cos(90^\circ - 2x) = 1 \\ \cos(x - 45^\circ) = -1 \end{cases} \iff \begin{cases} \cos 2(x - 45^\circ) = 1 \\ \cos(x - 45^\circ) = -1 \end{cases}$$
$$\iff \begin{cases} 2\cos^2(x - 45^\circ) - 1 = 1 \\ \cos(x - 45^\circ) = -1 \end{cases} \iff \cos(x - 45^\circ) = -1$$
$$\iff x - 45^\circ = 180^\circ + k360^\circ \iff x = 225^\circ + k360^\circ, \quad k \in \mathbb{Z}.$$

**Nhận xét.** Một số bạn cho lời giải trực tiếp bằng cách phân tích ra thừa số: đặt $x - 45^\circ = t$, thì $(1) \iff (1 + \cos t)(2\cos^2 t + 4\cos t - 7) = 0$.

*Nguyễn Văn Mậu*

---

## Bài T7/218

**Đề bài.** Cho đa thức $P(x) = (x^2 - 2)(x^2 - 3)(x^2 - 6)$. Chứng minh rằng với mọi số nguyên tố $p$ đều tìm được số nguyên dương $n$ để $P(n)$ chia hết cho $p$.

**Lời giải.** Với $p = 2$ ta chọn $n = 2$, với $p = 3$ chọn $n = 3$. Xét $p \ne 2, 3$. Ta hãy chứng minh nhận xét sau:

*Nếu $(a, p) = 1$ và $n^2 \not\equiv a \pmod p$ với $\forall n$ thì:*
$$a^{\frac{p-1}{2}} \equiv -1 \pmod p. \tag{1}$$

Thật vậy, với mỗi $k \in \{1, 2, \dots, p-1\}$ dễ chứng minh rằng tồn tại duy nhất $k' \in \{1, 2, \dots, p-1\}$ sao cho $kk' \equiv a \pmod p$. Vì $n^2 \not\equiv a \pmod p$ với mọi $n$ nên $k \ne k'$. Từ đó:
$$(p - 1)! \equiv (1 \cdot 1')(2 \cdot 2') \cdots (k \cdot k') \cdots \equiv a^{\frac{p-1}{2}} \pmod p.$$

Mà $(p - 1)! \equiv -1 \pmod p$ theo định lí Wilson. Do đó ta có $(1)$. Nhận xét được chứng minh.

Trở lại bài toán, giả sử $p \nmid P(n)$ với mọi $n$. Khi đó với mọi $n$: $n^2 \not\equiv 2 \pmod p$, $n^2 \not\equiv 3 \pmod p$ và $n^2 \not\equiv 6 \pmod p$. Theo nhận xét trên suy ra:
$$2^{\frac{p-1}{2}} \equiv -1 \pmod p, \qquad 3^{\frac{p-1}{2}} \equiv -1 \pmod p$$
$$\Rightarrow 6^{\frac{p-1}{2}} \equiv (-1)(-1) = 1 \pmod p,$$
mâu thuẫn với sự kiện $6^{\frac{p-1}{2}} \equiv -1 \pmod p$.

**Nhận xét.**
1. Mấu chốt của bài toán là chứng minh nhận xét $(1)$. Nhiều bạn đã phát hiện được điều đó nhưng chứng minh còn dài hoặc không chứng minh.
2. Từ cách giải trên dễ dàng chứng minh bài toán tổng quát với đa thức $P(x) = (x^2 - a)(x^2 - b)(x^2 - ab)$ ($a \ne b$). Có bạn cho rằng khẳng định của bài toán vẫn đúng nếu thay bằng đa thức $P(x) = (x^2 - 2)(x^2 - 3)$, nhưng điều này không đúng: chẳng hạn với $p = 5$, ta có $\forall n,\; n^2 \equiv 0, 1, 4 \pmod 5$, do đó $n^2 - 2 \not\equiv 0$ và $n^2 - 3 \not\equiv 0 \pmod 5$ với mọi $n$.
3. Số bạn tham gia giải bài toán này không nhiều; có $6$ bạn gửi lời giải đúng đến từ Nghệ An, Huế, TP Hồ Chí Minh, Hà Nội, Quảng Bình và Quảng Trị.

*Đặng Hùng Thắng*

---

## Bài T8/218

**Đề bài.** Cho số nguyên $n \ge 3$. Chứng minh rằng tồn tại hai hoán vị khác nhau $(s_1, s_2, \dots, s_n)$ và $(t_1, t_2, \dots, t_n)$ của $(1, 2, \dots, n)$ sao cho:
$$s_1 + 2s_2 + \dots + ns_n = t_1 + 2t_2 + \dots + nt_n.$$

**Lời giải** *(Theo Trịnh Hữu Trung, 11T Lam Sơn, Thanh Hóa)*. Xét bài toán tổng quát hơn: *"Cho số nguyên $n \ge 3$ và cho $n$ số thực đôi một khác nhau $a_1, a_2, \dots, a_n$. Chứng minh rằng tồn tại hai hoán vị $(b_1, b_2, \dots, b_n)$ và $(c_1, c_2, \dots, c_n)$ của $(a_1, a_2, \dots, a_n)$ thỏa mãn đồng thời các điều kiện sau:*
- *(i) $b_i \ne c_i,\; \forall i = \overline{1, n}$;*
- *(ii) $\displaystyle\sum_{i=1}^n a_i b_i = \sum_{i=1}^n a_i c_i$."*

*Chứng minh:*
- Với $n = 3$, ta có $(a_2, a_3, a_1)$ và $(a_3, a_1, a_2)$ là hai hoán vị thỏa mãn (i) và (ii).
- Với $n \ge 4$, dễ thấy $(a_2, a_3, \dots, a_n, a_1)$ và $(a_n, a_1, a_2, \dots, a_{n-1})$ là hai hoán vị thỏa mãn (i) và (ii).

Chọn $a_i = i,\; \forall i = \overline{1, n}$ và thay điều kiện (i) bởi điều kiện "nhẹ" hơn là hai hoán vị khác nhau, từ bài toán trên ta có bài toán đã ra.

**Nhận xét.** Đại đa số các bạn gửi lời giải tới tòa soạn đã giải theo phương pháp trên; tòa soạn ghi nhận đông đảo lời giải ngắn gọn của học sinh các trường chuyên trên cả nước (Đồng Nai, TP Hồ Chí Minh, Đà Nẵng, Huế, Quảng Ngãi, Hà Tĩnh, Quảng Bình, Nghệ An, Thanh Hóa, Nam Hà, Thái Bình, Hòa Bình, Hà Nội, Vĩnh Phú, Bắc Thái).

*Nguyễn Khắc Minh*

---

## Bài T9/218

**Đề bài.** Các cạnh $AC, AD, BC$ và $BD$ của tứ diện $ABCD$ tiếp xúc với mặt cầu $(S_o)$ bán kính $\rho$, tâm $I$ nằm trên cạnh $AB$. Còn các cạnh $CA, CB, DA$ và $DB$ thì tiếp xúc với mặt cầu $(S'_o)$ bán kính $r$, tâm $J$ nằm trên cạnh $CD$. Chứng minh hệ thức sau đây:
$$AB^4(CD^2 - 4r^2) = CD^4(AB^2 - 4\rho^2).$$

**Lời giải** *(của nhiều bạn)*. Giả sử mặt cầu $S_o(I, \rho)$ tiếp xúc với $AD, AC, BD, BC$ lần lượt ở $M, N, P, Q$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-07-t9-218.svg' | relative_url }}" alt="Hình vẽ tứ diện ABCD và mặt cầu tiếp xúc các cạnh Bài T9/218">
  <figcaption>Hình vẽ Bài T9/218</figcaption>
</figure>

Ta có $BP = BQ$; $IP = IQ = \rho$ nên $\triangle IBP = \triangle IBQ$, suy ra $\widehat{IBD} = \widehat{IBC}$. Chứng minh tương tự, ta được $\widehat{IAD} = \widehat{IAC}$. Do đó $\triangle ABD = \triangle ABC \Rightarrow AD = AC;\; BD = BC$.

Đối với mặt cầu $S'_o(J, r)$, chứng minh tương tự ta được $DA = DB$ và $CA = CB$. Như vậy:
$$AC = AD = BC = BD \quad (= a).$$

Từ đó dễ dàng thấy rằng $I$ là trung điểm của $AB$ và $J$ là trung điểm của $CD$. Đặt $AB = 2m$, $CD = 2n$, ta có hệ thức:
$$S(DAB) = 2S(DIA) = a\rho = m \cdot DI = m\sqrt{a^2 - m^2}.$$

Suy ra:
$$\rho = \frac{m}{a}\sqrt{a^2 - m^2}, \qquad \text{tương tự: } r = \frac{n}{a}\sqrt{a^2 - n^2}.$$

Từ đó ta được:
$$CD^2 - 4r^2 = 4(n^2 - r^2) = 4n^2\left(1 - \frac{a^2 - n^2}{a^2}\right) = 4\frac{n^4}{a^2} = \frac{CD^4}{4a^2},$$
$$AB^2 - 4\rho^2 = 4(m^2 - \rho^2) = 4m^2\left(1 - \frac{a^2 - m^2}{a^2}\right) = 4\frac{m^4}{a^2} = \frac{AB^4}{4a^2}.$$

Do đó ta được hệ thức cần tìm:
$$AB^4(CD^2 - 4r^2) = CD^4(AB^2 - 4\rho^2) = \frac{AB^4 CD^4}{4a^2}.$$

**Nhận xét.** Nhiều bạn tham gia giải bài toán này và hầu hết đều giải đúng, trừ một bạn kết luận sai ($ABCD$ là tứ diện đều!). Tuy nhiên lời giải của một số bạn còn rườm rà, chưa gọn.

*Nguyễn Đăng Phát*

---

## Bài T10/218

**Đề bài.** Lấy các cạnh $BC, CA$ và $AB$ của một tam giác $ABC$ làm đáy, dựng ra phía ngoài tam giác $ABC$ ba tam giác đều $A'BC, B'CA$ và $C'AB$. Gọi $A_0, A_1$; $B_0, B_1$ và $C_0, C_1$ lần lượt là trung điểm các cạnh $BC, B'C'$; $CA, C'A'$ và $AB, A'B'$ của hai tam giác $ABC, A'B'C'$. Chứng minh rằng các đoạn thẳng $A_0A_1, B_0B_1$ và $C_0C_1$ đồng quy và bằng nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-08-t10-218.svg' | relative_url }}" alt="Hình vẽ Bài T10/218 với ba tam giác đều dựng ngoài">
  <figcaption>Hình vẽ Bài T10/218</figcaption>
</figure>

**Lời giải.**

*Cách 1 (Dựa theo Trần Lực, 10CT Đào Duy Từ, Quảng Bình và nhiều bạn khác):*
- Trước hết, dễ dàng chứng minh rằng ba đoạn thẳng $AA', BB'$ và $CC'$ bằng nhau và đồng quy (đây là nội dung một bài toán cổ điển quen thuộc).
- Sau đó, chứng minh rằng bốn tam giác $ABC, A_0B_0C_0, A'B'C'$ và $A_1B_1C_1$ có cùng trọng tâm $G$. Thật vậy, nếu tam giác $ABC$ có hướng dương thì:
$$f(\overrightarrow{AC'} + \overrightarrow{BA'} + \overrightarrow{CB'}) = f(\overrightarrow{AC'}) + f(\overrightarrow{BA'}) + f(\overrightarrow{CB'}) = \overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \overrightarrow{0},$$
trong đó $f = Q_{+60^\circ}$ là phép quay véctơ góc $\varphi = +60^\circ$. Do đó $\overrightarrow{AC'} + \overrightarrow{BA'} + \overrightarrow{CB'} = \overrightarrow{0}$, suy ra hai tam giác $ABC$ và $C'A'B'$ có cùng trọng tâm.
- Để ý rằng $A_0B_0C_0$ và $A_1B_1C_1$ là tam giác trung bình của các tam giác $ABC$ và $A'B'C'$; do đó phép vị tự $V_G^{-1/2}$ tâm $G$, hệ số $k = -\dfrac{1}{2}$ biến $ABC$ thành $A_0B_0C_0$ và $A'B'C'$ thành $A_1B_1C_1$. Suy ra phép vị tự $V_G^{-1/2}$ biến các đoạn thẳng $AA', BB'$ và $CC'$ lần lượt thành các đoạn thẳng $A_0A_1, B_0B_1$ và $C_0C_1$. Bởi vậy ba đoạn thẳng này cũng đồng quy và bằng nhau.

*Cách 2 (Dựa theo Trần Quế Lâm, 12CT PTTH Đào Duy Từ, Quảng Bình):*
Trước hết chứng minh rằng các tam giác $A_1B_0C_0$, $B_1C_0A_0$ và $C_1A_0B_0$ là đều và dựng ra ngoài tam giác $A_0B_0C_0$. Thật vậy, ta có:
$$2\overrightarrow{A_1B_0} = \overrightarrow{C'A} + \overrightarrow{B'C} = f(\overrightarrow{C'B}) + f(\overrightarrow{B'A}) = f(\overrightarrow{C'B} + \overrightarrow{B'A}) = f(2\overrightarrow{A_1C_0}) = 2f(\overrightarrow{A_1C_0}),$$
hay $\overrightarrow{A_1B_0} = f(\overrightarrow{A_1C_0})$, trong đó $f = Q_{+60^\circ}$. Do đó $\triangle A_1B_0C_0$ là tam giác đều có hướng âm. Chứng minh tương tự với $B_1C_0A_0$ và $C_1A_0B_0$. Đối với tam giác $A_0B_0C_0$, ta trở về bài toán cổ điển quen thuộc và được điều phải chứng minh.

*Cách 3 (Dựa theo Lê Thanh Tùng, 8T PTNK Bỉm Sơn, Thanh Hóa và nhiều bạn lớp 9 THCS):*
Gọi $D$ là đỉnh thứ tư của hình bình hành $C'AB'D$, ta chứng minh rằng $\triangle DBC$ là tam giác đều, từ đó suy ra $\triangle A_1C_0B_0$ là đều. Thật vậy, đặt $\widehat{AB'D} = \widehat{AC'D} = \theta = 180^\circ - \widehat{B'AC'}$; ta được $\theta = 180^\circ - (360^\circ - 120^\circ - \widehat{BAC}) = -60^\circ + \widehat{BAC}$. Suy ra $\widehat{DB'C} = \widehat{BC'D} = \widehat{BAC}$, do đó $\triangle DB'C = \triangle BC'D = \triangle BAC$ (c.g.c), suy ra $DC = BD = BC$. Chứng minh tương tự cho hai tam giác còn lại.

**Nhận xét.**
1. Lời giải 2 (sử dụng phép quay véctơ) là lời giải ngắn gọn hơn cả.
2. Phần đông các bạn đã biết sử dụng tính chất của phép quay, tuy nhiên nhiều bài còn rườm rà.
3. Có $117$ bạn tham gia giải bài toán trên và cho lời giải đúng.
4. Tác giả đề toán này giải bằng phương pháp tọa độ; các cách dùng hệ thức lượng trong tam giác, tứ giác đều dài dòng, không đẹp.

*Nguyễn Đăng Phát*

---

## Bài L1/218

**Đề bài.** Một viên bi khối lượng $m$ có khoan một lỗ xuyên tâm và được lồng trên một thanh cứng thẳng sao cho bi có thể chuyển động dọc trên thanh với ma sát không đáng kể. Hai lò xo $L_1$ và $L_2$ có một đầu gắn chặt với viên bi và đầu còn lại gắn cố định vào các điểm $A$ và $B$ trên thanh cứng *(xem hình vẽ)*. Lúc đầu đặt thanh $AB$ nằm ngang và viên bi đứng yên ở vị trí $M$, khi đó lò xo $L_1$ bị nén một đoạn $a_1$, lò xo $L_2$ bị nén một đoạn $a_2$. Tại thời điểm $t = 0$ quay thanh $AB$ xung quanh $M$ tới vị trí thanh thẳng đứng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/222/figures/fig-09-l1-218.svg' | relative_url }}" alt="Hình vẽ Bài L1/218 — Thanh cứng AB với viên bi M và hai lò xo L1, L2">
  <figcaption>Hình vẽ Bài L1/218</figcaption>
</figure>

1. Hãy chứng minh là viên bi sẽ dao động điều hòa.
2. Cho biết biên độ dao động của viên bi là $9{,}8\,\text{cm}$ và gia tốc trọng trường là $9{,}8\,\text{m/s}^2$. Hãy tính chu kì dao động của viên bi.
3. Cho biết $m = 100\,\text{g}$, $a_1 = 15\,\text{cm}$ và $a_2 = 10\,\text{cm}$. Hãy tính độ cứng của hai lò xo $L_1$ và $L_2$.

**Hướng dẫn giải.**

1. Khi thanh $AB$ nằm ngang và viên bi đứng yên ở $M$ ta có:
$$k_1 a_1 = k_2 a_2. \tag{1}$$
Khi thanh $AB$ thẳng đứng, chọn vị trí cân bằng làm gốc tọa độ và trục $Ox$ hướng xuống dưới. Xét viên bi ở vị trí có tọa độ $x$, hợp lực tác dụng lên viên bi có hình chiếu lên trục $Ox$:
$$F = k_1(a_1 - x + x_0) - k_2(a_2 + x - x_0) + mg.$$
Chú ý đến $(1)$, ta được:
$$F = -(k_1 + k_2)x + (k_1 + k_2)x_0 + mg.$$
Tại $O$, $F = 0$ và $x = 0$ suy ra:
$$x_0 = -\frac{mg}{k_1 + k_2}, \tag{2}$$
và $F = -(k_1 + k_2)x$. Áp dụng định luật Newton suy ra:
$$x'' + \frac{k_1 + k_2}{m}x = 0 \Rightarrow x = A\sin(\omega t + \varphi) \quad \text{với } \omega^2 = \frac{k_1 + k_2}{m}.$$
Vậy viên bi dao động điều hòa.

2. Lúc $t = 0$, $x = x_0$ và $v = 0$, rút ra $\varphi = -\dfrac{\pi}{2}$ và:
$$A = \frac{mg}{k_1 + k_2}. \tag{4}$$
Từ đó suy ra $\omega = \sqrt{\dfrac{g}{A}}$ và chu kì dao động là:
$$T = 2\pi\sqrt{\frac{A}{g}} \approx 0{,}628\,\text{s}.$$

3. Từ $(1)$ và $(4)$ rút ra:
$$k_1 = \frac{a_2}{a_1 + a_2} \cdot \frac{mg}{A} = 4\,\text{N/m}; \qquad k_2 = \frac{a_1}{a_1 + a_2} \cdot \frac{mg}{A} = 6\,\text{N/m}.$$

**Nhận xét.** Có $4$ học sinh có lời giải tốt đến từ Nghệ An, Vĩnh Phú, Thái Bình và Hải Hưng.

*M.T.*

---

## Bài L2/218

**Đề bài.** Có $3$ điện trở $R_1: 30\,\Omega - 15\,\text{A}$; $R_2: 10\,\Omega - 5\,\text{A}$; $R_3: 20\,\Omega - 20\,\text{A}$, trong đó giá trị sau là dòng cao nhất mà các điện trở có thể chịu được.
1. Xác định cụm liên kết có thể có giữa ba điện trở này chịu được nguồn $U = 180\,\text{V}$.
2. Giả sử chọn liên kết $R_1 \parallel (R_2 + R_3)$ mắc nối tiếp với cụm bóng đèn loại $30\,\text{V} - 40\,\text{W}$. Tìm cách mắc để các bóng đèn sáng bình thường khi mắc toàn cụm vào nguồn điện không đổi $V = 220\,\text{V}$, sao cho cụm $R = R_1 \parallel (R_2 + R_3)$ không bị cháy. Bỏ qua giá trị điện trở của dây nối.

**Hướng dẫn giải.**

1. Trong $8$ liên kết giữa $3$ điện trở có $4$ liên kết sau đây chịu được $U = 180\,\text{V}$ (tức $U_{\max} \ge 180\,\text{V}$):
   - $R_1 + R_2 + R_3$ ($U_{\max} = 300\,\text{V}$)
   - $R_3 \parallel (R_1 + R_2)$ ($U_{\max} = 200\,\text{V}$)
   - $R_1 + (R_2 \parallel R_3)$ ($U_{\max} = 275\,\text{V}$)
   - $R_3 + (R_1 \parallel R_2)$ ($U_{\max} = 183{,}3\,\text{V}$).

2. Liên kết $R = R_1 \parallel (R_2 + R_3)$ có $U_{\max} = 150\,\text{V}$, vì vậy khi mắc nối tiếp $R$ với cụm bóng đèn để đưa vào nguồn $U = 220\,\text{V}$, muốn cho liên kết $R$ không bị cháy thì hiệu điện thế trên cụm bóng đèn phải có giá trị nhỏ nhất là $70\,\text{V}$. Ta có $R = 15\,\Omega$ và $U_R + U_D = 220\,\text{V}$; ngoài ra để đèn sáng bình thường thì $U_D$ phải là bội của $U_{\text{đ}} = 30\,\text{V} \Rightarrow U_D = n U_{\text{đ}}$ với $n$ nguyên dương. Từ đó suy ra chỉ với $n = 4 \Rightarrow U_D = 120\,\text{V} \Rightarrow U_R = 100\,\text{V}$. Công suất tiêu thụ của một khối bóng đèn là:
$$P'_{\text{đ}} = I_c \cdot U_{\text{đ}} = \frac{U_R}{R} \cdot U_{\text{đ}} = 200\,\text{W} \Rightarrow \text{có } 5 \text{ bóng mắc song song}.$$

Như vậy cần mắc nối tiếp $4$ nhóm bóng đèn, mỗi nhóm có $5$ bóng mắc song song.

**Nhận xét.** Có $2$ bạn gửi lời giải đúng đến từ Hải Hưng và Quảng Bình.
