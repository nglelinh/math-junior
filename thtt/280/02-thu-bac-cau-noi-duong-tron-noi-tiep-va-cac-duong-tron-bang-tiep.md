---
layout: thtt_article
title: "Thử bắc cầu nối đường tròn nội tiếp với các đường tròn bàng tiếp của tam giác"
slug: "02-thu-bac-cau-noi-duong-tron-noi-tiep-va-cac-duong-tron-bang-tiep"
section: "Dành cho Trung học cơ sở"
author: "Lê Quốc Hán (GV trường ĐHSP Vinh)"
issue: 280
month: "10"
year: 2000
magazine_pages: "2–4"
pages: "2–4"
lang: vi
permalink: /thtt/280/02-thu-bac-cau-noi-duong-tron-noi-tiep-va-cac-duong-tron-bang-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/photos/banner-thcs.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở">
</figure>

Hệ thức Ơle $d^2 = R^2 - 4Rr$ (chính xác là $d^2 = R^2 - 2Rr$), trong đó $d$ là khoảng cách từ tâm $O$ đường tròn ngoại tiếp đến tâm $I$ đường tròn nội tiếp tam giác $ABC$ và $R, r$ tương ứng là bán kính các đường tròn ấy, là một trong những hệ thức đẹp của hình học sơ cấp trong mặt phẳng. Tương tự, ta cũng có hệ thức $d_a^2 = R^2 + 2Rr_a$, trong đó $d_a$ là khoảng cách từ $O$ đến tâm $I_a$ đường tròn bàng tiếp góc $A$ của tam giác $ABC$ và $r_a$ là bán kính đường tròn này.

Để chứng minh hai hệ thức trên, ngoài việc sử dụng hệ thức lượng trong đường tròn (tính phương tích của điểm $I$, điểm $I_a$ đối với đường tròn $(O)$), ta còn dùng đến tính chất sau đây:

**Tính chất 1.** *Đường tròn $(O)$ đi qua trung điểm của đoạn $I_a I$.*

Ba mươi lăm năm nay, tôi thường tự hỏi: Nguyên nhân nào dẫn tới tính chất 1? (Bạn chớ vội kết luận đó là câu hỏi vớ vẩn. Kinh nghiệm học toán mấy chục năm qua cho tôi thấy rằng bất kì tính chất nào của toán học cũng có nguồn gốc sâu xa. Khám phá ra nguồn gốc ấy sẽ giúp chúng ta phát hiện nhiều tính chất mới thú vị liên quan đến tính chất này). Nếu xét riêng từng đường tròn bàng tiếp một, chúng ta khó tìm ra nguyên nhân dẫn đến tính chất 1, nhưng nếu xét đồng thời cả ba đường tròn bàng tiếp của tam giác $ABC$ ta thấy ngay $I$ chính là *trực tâm* của tam giác $I_a I_b I_c$, còn $I_a A, I_b B, I_c C$ là các *đường cao* của tam giác ấy. Vì vậy, đường tròn $(O)$ ngoại tiếp tam giác $ABC$ chính là *đường tròn chín điểm Ơle* của tam giác $I_a I_b I_c$. Đường tròn này đi qua các trung điểm của $I_a I, I_b I, I_c I$ đồng thời đi qua các trung điểm của $I_a I_b, I_b I_c$ và $I_c I_a$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/figures/fig-02-duong-tron-bang-tiep-h1.svg' | relative_url }}" alt="Hình 1: Tam giác ABC và tam giác tạo bởi ba tâm bàng tiếp IaIbIc">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $J$ là điểm đối xứng của $I$ qua $O$, khi đó $J$ là tâm đường tròn ngoại tiếp tam giác $I_a I_b I_c$.

Mặt khác, vì $I$ là trực tâm và $I_a A, I_b B, I_c C$ là các đường cao của $\triangle I_a I_b I_c$, nên dễ chứng minh:
$$\frac{IA}{I_a A} + \frac{IB}{I_b B} + \frac{IC}{I_c C} = 1 \implies \frac{r}{r_a} + \frac{r}{r_b} + \frac{r}{r_c} = 1 \implies \frac{1}{r_a} + \frac{1}{r_b} + \frac{1}{r_c} = \frac{1}{r}.$$
Suy ra:

**Tính chất 2.** *Trong tam giác $ABC$, ta có:*
$$\frac{1}{r_a} + \frac{1}{r_b} + \frac{1}{r_c} = \frac{1}{r}.$$

Tính chất 2 là một tính chất quen thuộc, nhưng cách chứng minh tính chất ấy theo cách nhìn trên đây có vẻ lạ hơn.

Sử dụng tính chất của các tứ giác nội tiếp $IBI_a C$, $ICI_b A$, $IAI_c B$ ta có:
$$\frac{r}{r_a} = \frac{IA}{I_a A} = \frac{IA}{I_b A} \cdot \frac{I_b A}{I_a A} = \operatorname{tg}\angle AI_b I \cdot \operatorname{tg}\angle CI_a I = \operatorname{tg}\frac{C}{2} \cdot \operatorname{tg}\frac{B}{2}.$$
Do đó:

**Tính chất 3.** *Trong tam giác $ABC$, ta có:*
$$\frac{r}{r_a} = \operatorname{tg}\frac{B}{2} \cdot \operatorname{tg}\frac{C}{2}.$$

Tương tự, từ tính chất 3, ta suy ra:
$$\frac{r}{r_b} = \operatorname{tg}\frac{A}{2} \cdot \operatorname{tg}\frac{C}{2}, \qquad \frac{r}{r_c} = \operatorname{tg}\frac{A}{2} \cdot \operatorname{tg}\frac{B}{2}.$$
Thay vào hệ thức trong tính chất 2 được:

**Hệ quả.** *Trong tam giác $ABC$, ta có:*
$$\operatorname{tg}\frac{A}{2}\cdot\operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{A}{2}\cdot\operatorname{tg}\frac{C}{2} + \operatorname{tg}\frac{B}{2}\cdot\operatorname{tg}\frac{C}{2} = 1.$$

Tính chất 3 có nhiều ứng dụng trong việc giải các bài toán liên quan đến đường tròn bàng tiếp tam giác. Chẳng hạn, dùng nó ta có thể giải dễ dàng bài toán sau đây (đã từng được chọn làm đề thi Olympic toán quốc tế).

**Tính chất 4.** *$M$ là một điểm bất kì trên cạnh $BC$ của tam giác $ABC$. Gọi $r, r_1, r_2$ là bán kính đường tròn nội tiếp và $\rho, \rho_1, \rho_2$ là bán kính đường tròn bàng tiếp góc $A$ của các tam giác $ABC, ABM$ và $ACM$. Chứng minh hệ thức:*
$$\frac{r}{\rho} = \frac{r_1}{\rho_1} \cdot \frac{r_2}{\rho_2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/figures/fig-02-duong-tron-bang-tiep-h2.svg' | relative_url }}" alt="Hình 2: Tam giác ABC với điểm M trên cạnh BC">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh.* Vì $\angle M_1 + \angle M_2 = 180^\circ \implies \dfrac{\angle M_1}{2} + \dfrac{\angle M_2}{2} = 90^\circ \implies \operatorname{tg}\dfrac{M_1}{2} = \operatorname{cotg}\dfrac{M_2}{2} \implies \operatorname{tg}\dfrac{M_1}{2}\cdot\operatorname{tg}\dfrac{M_2}{2} = 1$, nên
$$\frac{r_1}{\rho_1} \cdot \frac{r_2}{\rho_2} = \operatorname{tg}\frac{B}{2}\cdot\operatorname{tg}\frac{M_1}{2}\cdot\operatorname{tg}\frac{M_2}{2}\cdot\operatorname{tg}\frac{C}{2} = \operatorname{tg}\frac{B}{2}\cdot\operatorname{tg}\frac{C}{2} = \frac{r}{\rho}.$$

Cuối cùng, xin nhấn mạnh rằng, ngoài hệ thức Ơle, còn có nhiều hệ thức khác cho thấy sự tương tự giữa đường tròn bàng tiếp và đường tròn nội tiếp tam giác. Bạn sẽ tin điều này hơn, sau khi đã giải một loạt các bài toán sau đây.

**Bài toán 1.** Chứng minh rằng trong tam giác $ABC$, ta có:
a) $IA \cdot IB \cdot IC = 4Rr^2$ (nguyên văn in thiếu $IC$: $IA \cdot IB = 4Rr^2$);
b) $I_a A \cdot I_a B \cdot I_a C = 4Rr_a^2$.

**Bài toán 2.** Gọi $G$ là trọng tâm và $I$ là tâm đường tròn nội tiếp $\triangle ABC$. Gọi $G_1$ là trọng tâm tam giác $I_a I_b I_c$. Chứng minh rằng nếu $\operatorname{tg}\dfrac{B}{2}\cdot\operatorname{tg}\dfrac{C}{2} = \dfrac{1}{3}$ thì:
a) $IG$ song song với $BC$ (T4/277 THTT 7/2000);
b) $IG_1$ song song với $I_b I_c$.

**Bài toán 3.** Đường tròn nội tiếp $\triangle ABC$ tiếp xúc với $BC, AC, AB$ lần lượt tại $M, N, P$. Đường tròn bàng tiếp góc $A$ của $\triangle ABC$ tiếp xúc với $BC$, tia $AC$, tia $AB$ lần lượt tại $M', N', P'$. Chứng minh rằng:
a) $AM, BN, CP$ đồng quy tại một điểm (điểm Giécgôn);
b) $AM', BN', CP'$ đồng quy tại một điểm.

**Bài toán 4.** Trong $\triangle ABC$, kí hiệu $a = BC$, $p$ là nửa chu vi, $S$ là diện tích tam giác, $r$ và $r_a$ lần lượt là bán kính đường tròn nội tiếp và đường tròn bàng tiếp góc $A$. Chứng minh rằng:
a) $r = \dfrac{S}{p}$ và $r = (p - a)\operatorname{tg}\dfrac{A}{2}$;
b) $r_a = \dfrac{S}{p - a}$ và $r_a = p\operatorname{tg}\dfrac{A}{2}$.
