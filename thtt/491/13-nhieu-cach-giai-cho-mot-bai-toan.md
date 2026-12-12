---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 12 & Bài toán 14"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Đậu Công Nho (Nghệ An), Lê Mai (Hà Nội) & Nguyễn Anh Vũ (Bình Định)"
issue: 491
month: "05"
year: 2018
magazine_pages: "43–44"
pages: [45, 46]
lang: vi
permalink: /thtt/491/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 12
*Cho tam giác $ABC$ có $BC < BA$, đường phân giác $BE$ và đường trung tuyến $BD$ ($E, D \in AC$). Qua $C$ kẻ đường thẳng vuông góc với $BE$ tại $F$, cắt $BD$ tại $G$. Chứng minh rằng $GE \parallel BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-36-ncg-bai12.svg' | relative_url }}" alt="Hình vẽ Bài toán 12 chuyên mục Nhiều cách giải">
</figure>

**Phân tích.** Trong tam giác $BCD$: $GE \parallel BC \Leftrightarrow \dfrac{BG}{GD} = \dfrac{CE}{ED}$.

- **Cách 1 (Tính chất phân giác & Thales):** Gọi $K = CG \cap AB$. Vì $BF$ vừa là phân giác vừa là đường cao của $\triangle KBC$ nên $\triangle KBC$ cân tại $B$, $BK = BC$ và $FC = FK$. Lại có $D$ là trung điểm $AC$ nên $DF$ là đường trung bình $\triangle AKC \Rightarrow DF = \dfrac{1}{2}AK, DF \parallel AK$. Do đó $\dfrac{BG}{GD} = \dfrac{BK}{DF} = \dfrac{2BK}{AK}$ $(1)$. Theo tính chất phân giác $BE$:
  $$\frac{CE}{AE} = \frac{BC}{BA} \Rightarrow \frac{CE}{AE - CE} = \frac{BC}{BA - BC} \Rightarrow \frac{CE}{2DE} = \frac{BK}{AK} \Rightarrow \frac{CE}{DE} = \frac{2BK}{AK}. \quad (2)$$
  Từ $(1)$ và $(2)$ suy ra $\dfrac{BG}{GD} = \dfrac{CE}{DE} \Rightarrow GE \parallel BC$.

- **Cách 2 (Định lý Ceva):** Gọi $M = DF \cap BC$. Vì $DM \parallel AB$ và $AD = DC$ nên $MB = MC$ $(1)$. Trong $\triangle BCD$, ba đường $BE, CG, DM$ đồng quy tại $F$, theo định lý Ceva: $\dfrac{BG}{GD} \cdot \dfrac{DE}{EC} \cdot \dfrac{CM}{MB} = 1$ $(2)$. Kết hợp $(1)$ và $(2)$ suy ra $\dfrac{BG}{GD} = \dfrac{CE}{DE} \Rightarrow GE \parallel BC$.

- **Cách 3 (Hệ quả định lý Thales):** Ta có $AE = AD + DE = CE + 2DE \Rightarrow \dfrac{CE}{DE} = \dfrac{AE}{DE} - 2$. Mặt khác $\dfrac{BG}{GD} = \dfrac{2BK}{AK} = \dfrac{2(AB - AK)}{AK} = \dfrac{2AB}{AK} - 2 = \dfrac{AB}{DF} - 2 = \dfrac{AE}{DE} - 2 = \dfrac{CE}{DE} \Rightarrow GE \parallel BC$.

- **Cách 4 (Kẻ đường song song qua $D$):** Qua $D$ kẻ đường thẳng song song với $BC$ cắt $BF, CF$ tại $P, Q$. Ta có $\dfrac{DP}{MB} = \dfrac{DQ}{MC} = \dfrac{DF}{FM} \Rightarrow DP = DQ$ (do $MC = MB$). Lại có $\dfrac{DP}{BC} = \dfrac{DE}{EC}$ và $\dfrac{DQ}{BC} = \dfrac{DG}{GB}$, suy ra $\dfrac{DG}{GB} = \dfrac{DE}{EC} \Rightarrow GE \parallel BC$. *(Đậu Công Nho — GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An).*

- **Cách 5 (Định lý Menelaus — bạn Lê Quốc Bửu, Tây Ninh):** Áp dụng định lý Menelaus cho $\triangle BDM$ với cát tuyến $GFC$ được $\dfrac{GB}{GD} \cdot \dfrac{FD}{FM} \cdot \dfrac{CM}{CB} = 1 \Rightarrow \dfrac{GB}{GD} = \dfrac{2FM}{FD}$. Áp dụng định lý Menelaus cho $\triangle CDM$ với cát tuyến $EFB$ được $\dfrac{EC}{ED} \cdot \dfrac{FD}{FM} \cdot \dfrac{BM}{BC} = 1 \Rightarrow \dfrac{EC}{ED} = \dfrac{2FM}{FD}$. Suy ra $\dfrac{GB}{GD} = \dfrac{EC}{ED} \Rightarrow GE \parallel BC$. *(Lê Mai tổng hợp).*

## Bài toán 14 *(Đề nghị gửi lời giải trước ngày 30/6/2018)*
*Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình thang ($AD \parallel BC$) và $AD = 2BC$. Gọi $M, N$ lần lượt là trung điểm của $SA, SB$ và $P$ là giao điểm của $SC$ với mặt phẳng $(MND)$. Tính tỉ số $\dfrac{CP}{CS}$.*
*Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*
