---
layout: thtt_article
title: "Chứng minh một đường thẳng là tiếp tuyến của một đường tròn"
slug: chung-minh-mot-duong-thang-la-tiep-tuyen-mot-duong-tron
section: "Dành cho Trung học Cơ sở"
author: "Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: 504
month: "06"
year: 2019
magazine_pages: "1–2"
pages: [3, 4]
lang: vi
permalink: /thtt/504/chung-minh-mot-duong-thang-la-tiep-tuyen-mot-duong-tron/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/504/photos/header-thcs.webp' | relative_url }}" alt="Tiêu đề mục Dành cho Trung học Cơ sở">
</figure>

Để chứng minh một đường thẳng là tiếp tuyến của một đường tròn, ta thường sử dụng một trong các cách sau:

## Cách 1. Chứng minh đường thẳng và đường tròn chỉ có một điểm chung

**Bài toán 1.** *Cho tam giác $ABC$ có $\widehat{A} > \widehat{C}$. Trên cạnh $BC$ lấy điểm $D$ sao cho $\widehat{BAD} = \widehat{BCA}$. Chứng minh rằng $BA$ là tiếp tuyến của đường tròn ngoại tiếp $\triangle ACD$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/504/figures/hinh-01-tiep-tuyen-bai1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1: Chứng minh BA là tiếp tuyến của đường tròn (ACD)">
<figcaption>Hình vẽ Bài toán 1.</figcaption>
</figure>

**Lời giải.** Giả sử $BA$ và đường tròn $(ACD)$ có hai điểm chung $A, E$.
- Nếu $A$ nằm giữa $B$ và $E$ thì $\widehat{BAD} > \widehat{AED} = \widehat{ACD}$, trái giả thiết.
- Nếu $E$ nằm giữa $A$ và $B$ thì $\widehat{BCA} > \widehat{BCE} = \widehat{BAD}$, trái giả thiết.

Vậy $BA$ và $(ACD)$ chỉ có một điểm chung nên $BA$ là tiếp tuyến của $(ACD)$.

## Cách 2. Chứng minh khoảng cách từ tâm đường tròn đến đường thẳng bằng bán kính

**Bài toán 2.** *Cho tam giác $ABC$ có $AB = 13\text{ cm}, BC = 14\text{ cm}, CA = 15\text{ cm}$. Chứng minh rằng $BC$ là tiếp tuyến của đường tròn tâm $A$ bán kính $12\text{ cm}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/504/figures/hinh-02-tiep-tuyen-bai2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2: Tam giác ABC có các cạnh 13, 14, 15 và đường cao AH = 12">
<figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

**Lời giải.** Kẻ $AH \perp BC$, ta có $AB^2 - BH^2 = AC^2 - CH^2 \Rightarrow 13^2 - BH^2 = 15^2 - (14 - BH)^2 \Rightarrow BH = 5 \Rightarrow AH = \sqrt{13^2 - 5^2} = 12 = R$. Vậy $BC$ là tiếp tuyến của $(A; 12\text{ cm})$.

## Cách 3. Chứng minh đường thẳng vuông góc với bán kính tại một điểm trên đường tròn

**Bài toán 3.** *Từ một điểm $A$ ở ngoài đường tròn $(O)$ kẻ hai tiếp tuyến $AB, AC$ ($B, C$ là các tiếp điểm), kẻ đường kính $BD$. Đường thẳng qua $O$ và vuông góc với $AD$ cắt $BC$ tại $E$. Chứng minh rằng $ED$ là tiếp tuyến của đường tròn $(O)$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/504/figures/hinh-03-tiep-tuyen-bai3.svg' | relative_url }}" alt="Hình vẽ Bài toán 3: Chứng minh ED là tiếp tuyến của (O)">
<figcaption>Hình vẽ Bài toán 3.</figcaption>
</figure>

**Lời giải.** Gọi $I = OA \cap BC,\; K = OE \cap AD$ thì $\triangle OIE \backsim \triangle OKA \Rightarrow OI\cdot OA = OK\cdot OE$. Mặt khác $OD^2 = OB^2 = OI\cdot OA \Rightarrow OD^2 = OK\cdot OE \Rightarrow \triangle ODE \backsim \triangle OKD \Rightarrow \widehat{ODE} = \widehat{OKD} = 90^\circ$. Vậy $ED$ là tiếp tuyến của $(O)$.

## Cách 4. Sử dụng tính chất $\widehat{DAB} = \widehat{ACB}$ hoặc $DA^2 = DB \cdot DC$

**Bài toán 4 (Trích đề thi tuyển sinh lớp 10 THPT chuyên TP. Hà Nội 2017–2018).** *Cho $\triangle ABC$ nhọn ($AB < AC$) nội tiếp $(O)$, $AE$ là đường cao, $H$ là trực tâm, $D$ là trung điểm $BC$, $AD$ cắt $(O)$ tại $F$ ($F \neq A$). Tia $DH$ cắt $(O)$ tại $G$, $EF$ cắt $(O)$ tại $K$. Chứng minh $BC$ là tiếp tuyến của đường tròn ngoại tiếp $\triangle GKE$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/504/figures/hinh-04-tiep-tuyen-bai4.svg' | relative_url }}" alt="Hình vẽ Bài toán 4: Đường tròn (O) và tiếp tuyến BC của (GKE)">
<figcaption>Hình vẽ Bài toán 4.</figcaption>
</figure>

**Lời giải.** Dựng đường kính $AM$ của $(O)$; gọi $I, N$ là giao điểm thứ hai của $AE, GE$ với $(O)$. Tứ giác $BHCM$ là hình bình hành nên $H, D, M$ thẳng hàng. Từ $\widehat{AGD} = 90^\circ = \widehat{AED}$ suy ra $AGED$ nội tiếp $\Rightarrow \text{sđ}\widehat{IN} = \text{sđ}\widehat{FM}$ (1). Mặt khác $\text{sđ}\widehat{BI} = \text{sđ}\widehat{CM}$ (2). Từ (1) và (2) suy ra $\text{sđ}\widehat{BN} = \text{sđ}\widehat{CF} \Rightarrow \widehat{EGK} = \widehat{BEK}$. Vậy $BC$ là tiếp tuyến của $(GKE)$.

**Bài toán 5.** *Cho $\triangle ABC$ nhọn, đường cao $AD$, trực tâm $H$. Gọi $O$ là trung điểm $BC$. Lấy điểm $F$ sao cho $OF = OC$ và $\widehat{AFO} = 90^\circ$. Chứng minh $AF$ là tiếp tuyến của đường tròn ngoại tiếp $\triangle DHF$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/504/figures/hinh-05-tiep-tuyen-bai5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5: AF là tiếp tuyến của (DHF)">
<figcaption>Hình vẽ Bài toán 5.</figcaption>
</figure>

**Lời giải.** $AF$ là tiếp tuyến của đường tròn $(O)$ đường kính $BC$. Gọi $E = AC \cap (O)$ thì $B, H, E$ thẳng hàng. Vì $\triangle AEH \backsim \triangle ADC \Rightarrow AE\cdot AC = AH\cdot AD$, và $\triangle AEF \backsim \triangle AFC \Rightarrow AE\cdot AC = AF^2$. Do đó $AF^2 = AH\cdot AD$, suy ra $AF$ là tiếp tuyến của $(DHF)$.

## Bài tập tự luyện

1. Cho $\triangle ABC$ có $AB = 12\text{ cm}, AC = 16\text{ cm}, BC = 20\text{ cm}$. Chứng minh $BC$ là tiếp tuyến của đường tròn $(A; 9{,}6\text{ cm})$.
2. Cho tứ giác $ABCD$ nội tiếp $(O)$ đường kính $AC$ ($AB < BC$). Qua $A$ kẻ đường thẳng song song $CD$ cắt $BC$ tại $I$, $OI$ cắt $DB$ tại $F$. Chứng minh $FA$ là tiếp tuyến của $(O)$.
3. Hai đường tròn $(O)$ và $(O')$ cắt nhau tại $P, Q$. Vẽ tiếp tuyến chung $AB$ ($A \in (O), B \in (O')$, gần $P$ hơn $Q$). Dây cung $PC$ của $(O')$ là tiếp tuyến của $(O)$. Tia $AP$ cắt $BC$ tại $R$. Chứng minh $BP$ và $BR$ là tiếp tuyến của $(PQR)$.
4. Cho hình thoi $ABCD$ có $\widehat{ABC} = 60^\circ$. Lấy $E$ trên tia $BA$, $F$ trên tia $BC$ sao cho $E, D, F$ thẳng hàng. Gọi $I = CE \cap AF$. Chứng minh $CA$ là tiếp tuyến chung của $(AIE)$ và $(CIF)$.
5. Từ $C$ ngoài $(O)$ kẻ hai tiếp tuyến $CA, CB$. Lấy $E$ trên cung lớn $\widehat{AB}$ ($EA \neq EB$), $F$ là điểm đối xứng của $A$ qua $CE$. Chứng minh $CE$ là tiếp tuyến của $(BEF)$.
