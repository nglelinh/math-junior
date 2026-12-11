---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Bài toán 82 (IMO 1978) & Bài toán 84"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-82"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 553
month: 7
year: 2023
magazine_pages: "46"
lang: vi
permalink: /thtt/553/11-du-lich-the-gioi-qua-cac-bai-toan-hay-82/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Bài toán 82 (IMO 1978)

*Cho $P$ là điểm cố định nằm bên trong một hình cầu cho trước. Ba đoạn thẳng $PA, PB, PC$ vuông góc đôi một có ba đầu mút $A, B, C$ nằm trên mặt cầu. Gọi $Q$ là đầu mút thứ hai của đường chéo $PQ$ của hình hộp chữ nhật mà ba cạnh là $PA, PB, PC$. Tìm quỹ tích của điểm $Q$ khi ba điểm $A, B, C$ chạy trên mặt cầu.*

**Lời giải.**

- **Phần thuận.** Gọi $O$ là tâm hình cầu đã cho. Đặt $OP = d$. Gọi $(S)$ là mặt cầu $(O; R)$ đã cho (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-11-h1.svg' | relative_url }}" alt="Hình cầu (S) và hình hộp chữ nhật đường chéo PQ">
  <figcaption>Hình cầu $(S)$ và hình hộp chữ nhật có ba cạnh $PA, PB, PC$</figcaption>
</figure>

Ta có: $\overrightarrow{PQ} = \overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC}$. Do $PA, PB, PC$ đôi một vuông góc nên $PQ^2 = PA^2 + PB^2 + PC^2$.

Như vậy:
$$\begin{aligned}
OQ^2 = \overrightarrow{OQ}^2 &= (\overrightarrow{PQ} - \overrightarrow{PO})^2 \\
&= PQ^2 + PO^2 - 2\overrightarrow{PO}(\overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC}) \\
&= PQ^2 + PO^2 + OA^2 + OB^2 + OC^2 - (PA^2 + PB^2 + PC^2) - 3PO^2
\end{aligned}$$
hay $OQ^2 = 3R^2 - 2d^2 \quad (1)$. Vậy $Q$ nằm trên mặt cầu tâm $O$, bán kính bằng $\sqrt{3R^2 - 2d^2} > R$.

- **Phần đảo.** Lấy điểm $Q$ bất kỳ trên mặt cầu tâm $O$ bán kính $\sqrt{3R^2 - 2d^2} > R$. Ta phải chứng minh tồn tại một hình hộp chữ nhật nhận $PQ$ làm một đường chéo và có ba cạnh là $PA, PB, PC$ với $A, B, C$ nằm trên mặt cầu $(S)$ đã cho.

Thật vậy, trong trường hợp tổng quát $O$ không nằm trên $PQ$ và $(PQ, O)$ xác định một mặt phẳng $(\alpha)$ nào đấy. Nối $O$ với trung điểm $I$ của $PQ$, rồi qua điểm $G$ trên $PQ$ được xác định bởi $\overrightarrow{PG} = \frac{1}{3}\overrightarrow{PQ}$, dựng mặt phẳng $(\beta) \perp OI$, $(\beta)$ cắt mặt cầu $(S)$ theo một đường tròn $(C)$ nào đấy (xem hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/553/figures/fig-11-h2.svg' | relative_url }}" alt="Đường tròn (C) và tam giác ABC với trực tâm H, trọng tâm G, tâm ngoại tiếp W">
  <figcaption>Tam giác $ABC$ nội tiếp $(C)$ trong mặt phẳng $(\beta)$</figcaption>
</figure>

Kẻ $PH \perp (\beta)$ và $OW \perp (\beta)$. Dễ thấy rằng ba điểm $H, G, W$ thẳng hàng và $\overrightarrow{HG} = 2\overrightarrow{GW}$.

Trong mặt phẳng $(\beta)$ dựng tam giác $ABC$ nội tiếp $(C)$ nhận $G$ và $H$ theo thứ tự là trọng tâm và trực tâm (chỉ việc lấy $A$ tùy ý thuộc $(C)$ rồi dựng $BC$ tiếp theo). Nối $PA, PB, PC$ ta được $PABC$ là tứ diện trực tâm (các cạnh đối vuông góc) $(2)$.

Từ $(1)$ suy ra: $PQ^2 = PA^2 + PB^2 + PC^2$.

Từ $(2)$ suy ra: $AA' = BB' = CC'$.

Như vậy $AA' = BB' = CC' = PQ$. Suy ra $PA \perp PB$, $PA \perp PC$, $PB \perp PC$ và hình hộp $PAB'C.BC'QA'$ là hình hộp chữ nhật.

*Nhận xét.* Lời giải của một số bạn không đúng, một số bạn khác chỉ làm phần thuận mà "quên" không làm phần đảo nên lời giải cũng không chặt chẽ. — **Như Hoàng**

---

## Bài tập đề nghị — Bài toán 84

*Bạn đọc gửi lời giải về Tòa soạn TH&TT trước ngày 31/8/2023.*

**BÀI TOÁN 84.** *Tìm tất cả các cặp số nguyên dương $(a; b)$ thỏa mãn $a^{b^2} = b^a$.*

*Khánh Hữu (Hà Nội)*
