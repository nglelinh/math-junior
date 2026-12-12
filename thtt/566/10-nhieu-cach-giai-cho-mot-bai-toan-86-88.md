---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 86 – Đề bài toán 88)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-86-88"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Đức Tấn – Lê Mai – Trần Văn Hạnh"
issue: 566
month: 8
year: 2024
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/566/nhieu-cach-giai-cho-mot-bai-toan-86-88/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## BÀI TOÁN 86

*Cho tam giác $ABC$ cân tại $A$ nội tiếp đường tròn $(O)$. $M$ là điểm trên cung $AC$ không chứa điểm $B$. $D$ là hình chiếu vuông góc của $A$ trên $MB$. Chứng minh rằng:*
$$MB - MC = 2MD.$$

### Lời giải

**Cách 1.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-10-1.svg' | relative_url }}" alt="Bài toán 86 — Cách 1">
</figure>

Vẽ $AE$ vuông góc với $CM$ tại $E$. Ta có $\triangle DAB = \triangle EAC$ (cạnh huyền – góc nhọn) $\Rightarrow BD = CE$ và $AD = AE$. Từ đó $\triangle DAM = \triangle EAM$ (cạnh huyền – cạnh góc vuông) $\Rightarrow MD = ME$. Do đó:
$$MB - MC = (MD + BD) - (CE - ME) = (MD + BD) - (BD - MD) = 2MD.$$

**Cách 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-10-2.svg' | relative_url }}" alt="Bài toán 86 — Cách 2">
</figure>

Trên tia đối của tia $MC$ lấy điểm $F$ sao cho $MF = MD$. Ta có $\widehat{AMD} = \widehat{ACB} = \widehat{ABC} = \widehat{AMF}$ nên $\triangle DAM = \triangle FAM$ (c.g.c) $\Rightarrow AD = AF$, kết hợp với $\widehat{ADM} = \widehat{AFM} = 90^\circ$ suy ra $\triangle DAB = \triangle FAC$ (cạnh huyền – cạnh góc vuông) $\Rightarrow BD = CF$. Do đó:
$$MB - MC = (MD + BD) - (CF - MF) = (MD + BD) - (BD - MD) = 2MD.$$

**Cách 3.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-10-3.svg' | relative_url }}" alt="Bài toán 86 — Cách 3">
</figure>

Trên tia đối của tia $MB$ lấy điểm $K$ sao cho $MK = MC$. Ta có $\widehat{AMC} + \widehat{ABC} = \widehat{AMK} + \widehat{AMB} = 180^\circ$ và $\widehat{ABC} = \widehat{AMB}$ ($= \widehat{ACB}$) nên $\widehat{AMC} = \widehat{AMK}$. Từ đó $\triangle AMC = \triangle AMK$ (c.g.c) $\Rightarrow AC = AK \Rightarrow AB = AK \Rightarrow \triangle ABK$ cân tại $A \Rightarrow BD = KD$. Do đó:
$$MB - MC = (MD + BD) - MK = (MD + BD) - (KD - MD) = 2MD.$$

**Cách 4.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-10-4.svg' | relative_url }}" alt="Bài toán 86 — Cách 4">
</figure>

Trên tia đối của tia $DM$ lấy điểm $N$ sao cho $DN = DM$. Khi đó $\triangle AMN$ cân tại $A \Rightarrow AN = AM$; $\widehat{AMN} = \widehat{ANM}$. Từ đó $\widehat{AMN} = \widehat{ACB} = \widehat{ABC} \Rightarrow \widehat{ANB} = \widehat{AMC}$, mà $\widehat{ABN} = \widehat{ACM}$ nên $\widehat{BAN} = \widehat{CAM}$, kết hợp với $AB = AC, AN = AM$ suy ra $\triangle ABN = \triangle ACM$ (c.g.c) $\Rightarrow BN = CM$. Do đó:
$$MB - MC = MB - BN = MN = 2MD.$$

**Cách 5.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-10-5.svg' | relative_url }}" alt="Bài toán 86 — Cách 5">
</figure>

Trên tia $BM$ lấy điểm $I$ sao cho $BI = MC$. Khi đó $\triangle ABI = \triangle ACM$ (c.g.c) $\Rightarrow AI = AM$. $\triangle AIM$ cân tại $A$ nên $DI = DM$. Do đó:
$$MB - MC = MB - BI = MI = 2MD.$$

**Cách 6.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-10-6.svg' | relative_url }}" alt="Bài toán 86 — Cách 6">
</figure>

Gọi $S, L$ lần lượt là trung điểm của $MB, BC$. Vì $\triangle ABC$ cân tại $A$ nên $AL \perp BC$, suy ra $A, O, L$ thẳng hàng. $SL$ là đường trung bình của $\triangle BCM$ nên $\widehat{BSL} = \widehat{BMC} = \widehat{BAC} = 2\widehat{BAL} = 2\widehat{BDL}$ (do tứ giác $ABLD$ nội tiếp) $\Rightarrow \widehat{BDL} = \widehat{SLD} \Rightarrow \triangle SDL$ cân tại $S \Rightarrow DS = SL = \dfrac{MC}{2}$. Do đó:
$$MB - MC = 2BS - 2SL = 2MS - 2DS = 2MD.$$

*— Nguyễn Đức Tấn (TP. Hồ Chí Minh)*

*Nhận xét (Lê Mai, Hà Nội):* Hoan nghênh các bạn Đặng Hoàng Lương (Nghệ An), Trương Mỹ Hạnh (Lâm Đồng), Nguyễn Thành Nhân, Nguyễn Hùng Cường (Bình Định), Lương Sỹ An, Nguyễn Thiện Khiêm, Huỳnh Trịnh Vĩnh Phúc (TP. Hồ Chí Minh) đã đóng góp nhiều cách giải hay.

## ĐỀ BÀI TOÁN 88

*(Mời các bạn gửi lời giải về Tòa soạn trước ngày 30/9/2024)*

**BÀI TOÁN 88.** *Giải phương trình*
$$x^3 - 2\sqrt{x + 2} - 4 = 0.$$

*— Trần Văn Hạnh (GV ĐH Phạm Văn Đồng, Quảng Ngãi)*
