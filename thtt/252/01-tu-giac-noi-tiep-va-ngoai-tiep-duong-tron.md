---
layout: thtt_article
title: "Tứ giác nội tiếp và ngoại tiếp đường tròn"
slug: "01-tu-giac-noi-tiep-va-ngoai-tiep-duong-tron"
section: "Dành cho các bạn Trung học cơ sở"
author: "Lê Quốc Hán (Nghệ An)"
issue: 252
month: "06"
year: 1998
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/252/01-tu-giac-noi-tiep-va-ngoai-tiep-duong-tron/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/photos/danh-cho-thcs.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở">
</figure>

Đọc tiêu đề bài báo, chắc chắn nhiều bạn sẽ băn khoăn: tứ giác nội tiếp và tứ giác ngoại tiếp đường tròn là những vấn đề quá quen thuộc đối với toán học phổ thông, liệu còn gì mới để trao đổi? Xin thưa: có đấy! Bởi vì, khi con người còn tồn tại trên trái đất, thì vẫn còn nhiều bí mật ngay cả với những đối tượng gần gũi nhất còn được khám phá (*Số nguyên tố là loại số "đơn giản" nhất, nhưng một công thức chung biểu diễn các số nguyên tố vẫn còn là ước mơ xa của loài người!*).

Trở lại vấn đề của chúng ta. Xin nhắc lại rằng: *nếu qua các đỉnh của một tứ giác vẽ được một đường tròn, thì tứ giác đã cho được gọi là một tứ giác nội tiếp*. Điều này không phải bao giờ cũng thực hiện được, mà phải ấn định lên tứ giác một số điều kiện nào đó. Những điều kiện ấy có thể là điều kiện cần, cũng có thể là điều kiện đủ. Xin bạn hãy khảo sát mệnh đề sau:

**Mệnh đề.** *Đối với tứ giác $ABCD$ cho trước, các khẳng định sau là tương đương:*

1) $ABCD$ là tứ giác nội tiếp.
2) $\widehat{A} + \widehat{C} = \widehat{B} + \widehat{D} = 180^\circ$.
3) $\widehat{ABD} = \widehat{ACD}$ *(bản in gốc ghi nhầm $\angle ABC = \angle ACD$)*.
4) $AC \cdot BD = AB \cdot CD + AD \cdot BC$.
5) $MA \cdot MC = MB \cdot MD$, trong đó $M = AC \cap BD$.
6) $H, I, K$ thẳng hàng *(với $H, I, K$ là chân đường vuông góc hạ từ $D$ xuống $AB, BC, CA$)*.
7) $R_a \cdot R_b = R_c \cdot R_d$, trong đó $R_a, R_b, R_c, R_d$ là bán kính đường tròn ngoại tiếp các tam giác $ABD, ABC, BCD, CDA$.
8) Tứ giác $O_1O_2O_3O_4$ là hình chữ nhật, trong đó $O_1, O_2, O_3, O_4$ là tâm đường tròn nội tiếp các tam giác $ABD, ABC, BCD, CDA$.
9) $S = \sqrt{(p-a)(p-b)(p-c)(p-d)}$, trong đó $a = AB, b = BC, c = CD, d = DA$ và $p = \dfrac{a+b+c+d}{2}$.

Sự tương đương giữa các khẳng định trên, hầu hết đã được các sách giáo khoa và các sách tham khảo trình bày (1, 2, 3, 5), hoặc là những định lí mang tên các nhà toán học, (4) là nội dung *định lí Ptôlêmê*, (6) là nội dung *đường thẳng Simson*..., hoặc đã được đăng trong tạp chí "Toán học và tuổi trẻ" ở mục "Đề ra kì này" (7, 8). Tuy nhiên, hầu hết các khẳng định ấy đều nêu lên dưới dạng điều kiện *cần*, và tác giả bài báo này đã kiểm tra một cách cẩn thận rằng chúng cũng là điều kiện *đủ*. Ta có thể chứng minh được: *"Nếu tứ giác $ABCD$ là tứ giác nội tiếp thì*
$$\frac{AB}{DH} + \frac{BC}{DI} = \frac{CA}{DK}$$
*trong đó $H, I, K$ là chân đường vuông góc hạ từ $D$ xuống $AB, BC, CA$."*

Dưới đây là hai phép chứng minh:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/252/figures/fig-01-tu-giac-noi-tiep.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD với các chân đường vuông góc H, I, K hạ từ D xuống AB, BC, CA và điểm E trên AC">
  <figcaption>Hình vẽ minh họa cho hai phép chứng minh hệ thức $\dfrac{AB}{DH} + \dfrac{BC}{DI} = \dfrac{CA}{DK}$.</figcaption>
</figure>

## Phương pháp chứng minh thứ nhất

*(Bắt chước cách chứng minh định lí Ptôlêmê)*

Trên $AC$ lấy điểm $E$ sao cho $\widehat{EDA} = \widehat{BDC}$.

Từ giả thiết $ABCD$ là tứ giác nội tiếp, suy ra:
$$\triangle DAE \sim \triangle DBC \implies \frac{EA}{DK} = \frac{BC}{DI} \quad (1)$$
và:
$$\triangle DCE \sim \triangle DBA \implies \frac{CE}{DK} = \frac{AB}{DH} \quad (2)$$

Cộng từng vế $(1)$ và $(2)$, ta có:
$$\frac{CA}{DK} = \frac{AB}{DH} + \frac{BC}{DI}.$$

## Phương pháp chứng minh thứ hai

*(Sử dụng định nghĩa hàm số cotang của góc nhọn)*

Từ tứ giác $ABCD$ nội tiếp, ta có $\widehat{DCI} = \widehat{DAB}$, $\widehat{DCK} = \widehat{DBA}$ và $\widehat{DAK} = \widehat{DBC}$. Suy ra:
$$\frac{CI}{DI} = \frac{HA}{DH}, \quad \frac{CK}{DK} = \frac{HB}{DH} \quad \text{và} \quad \frac{KA}{DK} = \frac{BI}{DI} = \frac{BC}{DI} + \frac{CI}{DI}.$$
*(Bản in gốc in nhầm mẫu số ở số hạng $\dfrac{BC}{DC}$, đúng phải là $\dfrac{BC}{DI}$.)*

Cộng từng vế ba đẳng thức đó, ta có điều phải chứng minh.

---

Điều muốn tâm sự ở đây là: Cho đến nay, tác giả bài báo này chưa chứng minh được khẳng định ngược lại: *"Hệ thức trên là điều kiện đủ để $ABCD$ nội tiếp được trong một đường tròn"*.

Cuối cùng, nếu các bạn đã giải quyết được vấn đề đó, xin bạn hãy nối thêm điều kiện 10 cho mệnh đề trên; và phát biểu (sau khi đã chứng minh cẩn thận) một mệnh đề tương tự cho tứ giác ngoại tiếp, hoặc một tứ giác vừa nội tiếp vừa ngoại tiếp (tất nhiên với những đường tròn có thể khác nhau). Để tiếp sức một phần cho các bạn, xin nêu lên một số bài tập sau:

## Bài tập đề nghị

1. Chứng minh rằng $ABCD$ là tứ giác ngoại tiếp khi và chỉ khi các đường tròn nội tiếp hai tam giác $ABC$ và $ACD$ tiếp xúc nhau.
2. Chứng minh rằng $ABCD$ là tứ giác nội - ngoại tiếp khi và chỉ khi $S = \sqrt{abcd}$.
3. Giả sử tồn tại một đường tròn tiếp xúc với bốn cạnh $AB, BC, CD, DA$ của tứ giác $ABCD$ tại $M, N, P, Q$. Chứng minh rằng $ABCD$ là tứ giác nội tiếp khi và chỉ khi $MP \perp NQ$.
4. Giả sử tồn tại một đường tròn có tâm trên cạnh $AB$ và tiếp xúc với ba cạnh còn lại của tứ giác $ABCD$. Chứng minh rằng điều kiện cần và đủ để tứ giác $ABCD$ nội tiếp được một đường tròn là:
$$AB = AD + DC + CB.$$
