---
layout: thtt_article
title: "Đường \"Vỏ sò\" Nicomède và ứng dụng của nó vào việc dựng nghiệm thực của phương trình bậc 3"
slug: "03-duong-vo-so-nicomede-va-ung-dung"
section: "Bạn có biết?"
author: "Nguyễn Cang"
issue: 205
month: "7"
year: 1994
magazine_pages: "9, Bìa 3"
pages: "9, Bìa 3"
lang: vi
permalink: /thtt/205/03-duong-vo-so-nicomede-va-ung-dung/
---

### A — Đường "vỏ sò" của Nicomède

Nhà toán học Nicomède ở vùng Tiểu Á (thế kỉ thứ hai trước công nguyên) đã đưa ra một đường cong để giải bài toán chia ba một góc bất kì.

Ta đã biết một góc tù nào cũng phân tích được thành một góc vuông và một góc nhọn. Chia ba một góc vuông là việc dễ. Ta chỉ bàn đến việc chia ba một góc nhọn bất kì.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-04-nicomede-h1.svg' | relative_url }}" alt="Đường vỏ sò Nicomède (N) dùng để chia ba góc nhọn BAC">
  <figcaption>Hình 1 — Đường conchoïde (vỏ sò) Nicomède $(N)$</figcaption>
</figure>

Ở hình vẽ trên, $BAC$ là một góc nhọn và giả sử $AC = 1$. Cho $(D)$ là một đường thẳng vuông góc với $AB$ và đi qua $C$.

Với mọi điểm $M$ của $(D)$ ta lấy một điểm $M'$ tương ứng sao cho $MM' = 2$. Khi $M$ chạy liên tục trên $(D)$ thì $M'$ vẽ nên một đường cong $(N)$ gọi là đường "vỏ sò" (*conchoïde*) Nicomède. Có thể nói $(N)$ là đường conchoïde của $(D)$ có cực là $A$ và môđun $2$. Góc nhọn mà ta muốn chia $3$ là góc $BAC$.

Muốn vẽ đường conchoïde $(N)$ ta có thể vẽ theo $2$ cách:

- Vẽ từng điểm (ứng với $M$ là $M'$ sao cho $MM' = 2$).
- Vẽ theo cách Nicomède đã dùng: Ta dùng một cây thước (xem Hình 2) ở trên đó có $2$ điểm $M$ và $M'$ sao cho $MM' = 2$. Điểm $M$ sẽ chạy trên đường thẳng vuông góc $(D)$ với $AB$ đi qua $C$ và điểm $M'$ sẽ vạch nên đường conchoïde do trên thước có một cái rãnh và trong rãnh đó có con chạy. Điểm $A$ dĩ nhiên được cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-05-nicomede-h2.svg' | relative_url }}" alt="Cây thước conchoïde Nicomède có rãnh trượt qua điểm A cố định">
  <figcaption>Hình 2 — Thước vẽ đường conchoïde của Nicomède</figcaption>
</figure>

Bây giờ ta chú ý là đường conchoïde $(N)$ giúp ta chia ra ba phần bằng nhau góc $BAC$. Thật vậy nhìn hình vẽ $CF' \parallel AB$. Điểm $F'$ ở trên conchoïde nên $EF' = 2$. Nếu $F$ là trung điểm của $EF'$ thì $FE = FF' = FC = AC = 1$. Vậy các tam giác $AFC$ và $FCF'$ là cân, do đó:

$$\widehat{BAE} = \frac{1}{3}\widehat{BAC}.$$

### B — Dựng các nghiệm thực của một phương trình bậc 3

Ta đã biết một phương trình bậc 3

$$X^3 + aX^2 + bX + c = 0$$

bao giờ cũng đưa về được phương trình bậc 3 có dạng:

$$x^3 + px + q = 0, \quad p, q \in \mathbb{R} \qquad (1)$$

bằng cách đặt $x = X + \dfrac{a}{3}$.

Để cho $3$ nghiệm đều thực cả thì điều kiện là:

$$4p^3 + 27q^2 \le 0,$$

điều này dẫn đến $p \le 0$. Ta giả sử $p \ne 0$ để loại trừ nghiệm tầm thường.

François Viète (nhà toán học Pháp ở thế kỉ 16) đã đưa ra định lí:

*Cho phương trình $(1)$: $x^3 + px + q = 0$ với hệ số thực và các nghiệm đều thực. Có thể dựng được $3$ nghiệm của phương trình $(1)$ bằng thước, compa và công cụ chia $3$ một góc (như conchoïde Nicomède).*

Người ta đưa phương trình $(1)$ về phương trình

$$\cos 3\theta - h = 0 \qquad (2)$$

bằng cách đặt $x = \rho\cos\theta$ và xác định $\rho$ bằng cách cho $(1)$ và $(2)$ tương đương. Kết quả ta có phương trình:

$$\cos 3\theta + \frac{q}{2\sqrt{\dfrac{-p^3}{27}}} = 0. \qquad (3)$$

Nếu $\theta_0$ là một nghiệm của $(3)$ thì $\theta_0 + \dfrac{2\pi}{3}$ và $\theta_0 - \dfrac{2\pi}{3}$ cũng là nghiệm của $(3)$.

Cuối cùng phương trình $(1)$ có nghiệm là:

$$x_1 = 2\sqrt{\frac{-p}{3}}\cos\theta_0, \qquad x_2 = 2\sqrt{\frac{-p}{3}}\cos\left(\theta_0 + \frac{2\pi}{3}\right), \qquad x_3 = 2\sqrt{\frac{-p}{3}}\cos\left(\theta_0 - \frac{2\pi}{3}\right).$$

Ta dựng các nghiệm $x_1, x_2, x_3$ như sau (xem Hình 3):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/205/figures/fig-06-nicomede-h3.svg' | relative_url }}" alt="Cách dựng hình học 3 nghiệm thực x1, x2, x3 của phương trình bậc 3 bằng hai đường tròn (Gamma), (C) và tam giác đều M1M2M3">
  <figcaption>Hình 3 — Dựng hình học ba nghiệm thực $x_1, x_2, x_3$ của phương trình $x^3 + px + q = 0$</figcaption>
</figure>

1. Dựng một đường tròn $(\Gamma)$ tâm $O$ đi qua $I$ với quy ước $OI = 1$. Dựng một đường tròn $(C)$ tâm $O$ có bán kính $2\sqrt{\dfrac{-p}{3}}$.
2. Dựng điểm $H$ trên $Ox$ sao cho:

$$\overline{OH} = \frac{-q}{2\sqrt{\dfrac{-p^3}{27}}}.$$

Những cách dựng này đều làm được bằng thước và compa với quy ước $OI = 1$.

Để cho phương trình có $3$ nghiệm thực nên $4p^3 + 27q^2 \le 0$ và như vậy:

$$\left|\overline{OH}\right| = \left|\frac{-q}{2\sqrt{\dfrac{-p^3}{27}}}\right| \le 1.$$

3. Dựng đường thẳng vuông góc với $Ox$, đi qua $H$, cắt đường tròn $(\Gamma)$ tại $U$, ta có:

$$\cos\widehat{HOU} = \overline{OH}.$$

4. Dùng thước "conchoïde Nicomède" ta có nửa đường thẳng $Ot$ chia góc $\widehat{HOU}$ ra $3$ phần bằng nhau, và $Ot$ cắt đường tròn $(C)$ tại $M_1$:

$$\theta_0 = \widehat{HOM_1} = \frac{1}{3}\widehat{HOU}.$$

5. Tiếp theo dựng $M_2, M_3$ trên $(C)$ sao cho tam giác $M_1 M_2 M_3$ là tam giác đều. Các hoành độ $x_1, x_2, x_3$ của các điểm $M_1, M_2, M_3$ là nghiệm của phương trình $x^3 + px + q = 0$.
