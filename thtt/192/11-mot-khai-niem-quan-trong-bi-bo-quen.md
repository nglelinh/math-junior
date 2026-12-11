---
layout: thtt_article
title: "Một khái niệm quan trọng bị bỏ quên"
slug: "11-mot-khai-niem-quan-trong-bi-bo-quen"
section: "Ống kính cải cách dạy và học toán"
author: "Lê Quốc Hán"
issue: 192
month: "6"
year: 1993
magazine_pages: "15"
lang: vi
permalink: /thtt/192/11-mot-khai-niem-quan-trong-bi-bo-quen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/photos/ong-kinh.webp' | relative_url }}" alt="Tiêu mục Ống kính cải cách dạy và học toán">
</figure>

Trong sách giáo khoa hình học thuộc chương trình cải cách giáo dục hiện nay, thiếu vắng một khái niệm rất quan trọng và quen thuộc: khái niệm **đường tròn bàng tiếp** của tam giác. Bài báo này xin bổ sung khiếm khuyết đó.

Xét tam giác $ABC$. Khi đó phân giác trong góc $A$, phân giác ngoài góc $B$ và phân giác ngoài góc $C$ sẽ cắt nhau tại một điểm $I$. Kẻ $IH \perp AB$, $IK \perp BC$ và $IJ \perp AC$. Dễ chứng minh $IH = IK = IJ$. Do đó đường tròn tâm $I$ sẽ tiếp xúc với cạnh $BC$ tại $K$, hai cạnh $AB$ và $AC$ kéo dài tại $H$ và $J$. Đường tròn này được gọi là *bàng tiếp góc $A$*, và bán kính được ký hiệu là $r_a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/figures/fig-duong-tron-bang-tiep.svg' | relative_url }}" alt="Đường tròn bàng tiếp góc A của tam giác ABC">
  <figcaption>Đường tròn bàng tiếp $(I, r_a)$ góc $A$ của $\triangle ABC$</figcaption>
</figure>

Một tam giác có $3$ vòng tròn ứng với các góc $A, B, C$.

### Kết quả 1
$$r_a = p \tan\frac{A}{2} \quad \text{với } p = \frac{a + b + c}{2}.$$

*Chứng minh.* Vì $AH + AJ = AB + BH + AC + CJ = AB + AC + BK + CK = a + b + c = 2p \Rightarrow AH = p$. Trong tam giác vuông $AHI$, ta có $IH = AH \tan\dfrac{A}{2}$ hay $r_a = p \tan\dfrac{A}{2}$.

### Kết quả 2
$$r_a = \frac{S}{p - a} \quad \text{với } S = S_{\triangle ABC}.$$

*Chứng minh.* Ta có:
$$S_{\triangle ABC} = S_{\triangle IAB} + S_{\triangle IAC} - S_{\triangle IBC} \Rightarrow S = \frac{1}{2}c\cdot r_a + \frac{1}{2}b\cdot r_a - \frac{1}{2}a\cdot r_a = \frac{b + c - a}{2}r_a = (p - a)r_a \Rightarrow r_a = \frac{S}{p - a}.$$

- **Bài tập 1:** Chứng minh rằng trong tam giác $ABC$, ta có $\dfrac{1}{r_a} + \dfrac{1}{r_b} + \dfrac{1}{r_c} = \dfrac{1}{r}$.
- **Bài tập 2:** Xác định hình dạng tam giác $ABC$, biết $r_a = r + r_b + r_c$. *(Bộ đề thi Đại học, đề 24, câu III (2)).*
- **Bài tập 3:** Chứng minh rằng trong tam giác $ABC$, ta có: $r \cdot r_c \le \dfrac{c^2}{4}$. *(Bộ Đ.T.Đ.H, đề 115 (IV)).*

### Kết quả 3
*Cho tam giác $ABC$ ngoại tiếp vòng tròn tâm $E$, bán kính $r$ và $I$ là tâm đường tròn bàng tiếp góc $A$. Khi đó đường tròn ngoại tiếp $\triangle ABC$ đi qua trung điểm của $EI$.*

*Chứng minh.* $EB \perp EI$ vì là phân giác của $2$ góc kề bù. Gọi $M$ là giao điểm của đường tròn ngoại tiếp $\triangle ABC$ với $EI$ thì $\widehat{MBE} = \widehat{B_2} + \widehat{B_3}$ và $\widehat{BIM} = \widehat{B_1} + \widehat{A_1}$ *(góc ngoài của $\triangle ABM$ là $\widehat{BME}$ hoặc xét $\triangle MBE$: $\widehat{MEB} = \widehat{A_1} + \widehat{B_1}$)* mà $\widehat{B_2} = \widehat{B_1}$ (gt), $\widehat{B_3} = \widehat{A_2}$ (cùng chắn $\widehat{MC}$) $= \widehat{A_1}$ (gt) nên $\triangle MBE$ cân tại $M \Rightarrow MB = ME$. Từ đó $EM = MI$.

- **Bài tập 4:** Dựng tam giác $ABC$ biết tâm $O$ của đường tròn ngoại tiếp, tâm $E$ của đường tròn nội tiếp và tâm $I$ của đường tròn bàng tiếp góc $A$ của $\triangle ABC$.
- **Bài tập 5:** Dựng tam giác $ABC$ biết tâm của ba đường tròn bàng tiếp $\widehat{A}, \widehat{B}, \widehat{C}$ của nó.
- **Bài tập 6:** $\triangle ABC$ nội tiếp đường tròn $(O; R)$. Gọi $(I, r_a)$ là đường tròn bàng tiếp $\widehat{A}$ của $\triangle ABC$ và $d_a = OI$. Chứng minh hệ thức:
$$d_a^2 = R^2 + 2Rr_a.$$
