---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 61 & Đề bài toán 63"
slug: "10-nhieu-cach-giai-cho-mot-bai-toan-61"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Thanh Hưng, Lê Mai & Nguyễn Văn Xá"
issue: 541
month: 7
year: 2022
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/541/10-nhieu-cach-giai-cho-mot-bai-toan-61/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/541/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải bài toán 61

**BÀI TOÁN 61 (trích Đề thi vô địch Vương quốc Anh).** *Cho tam giác $ABC$ cân tại $A$ nội tiếp đường tròn $(O)$. $D, E$ lần lượt là trung điểm của $AB$ và $AC$. $G$ là trọng tâm của tam giác $ADC$. Chứng minh $GO$ vuông góc với $DC$.*

**Bổ đề.** *Cho tam giác $ABC$ có $H$ là điểm thuộc đường cao $CE$. Điểm $H$ là trực tâm của tam giác $ABC$ khi và chỉ khi xảy ra hệ thức $EA \cdot EB = EH \cdot EC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-0.svg' | relative_url }}" alt="Hình vẽ Bổ đề Bài toán 61">
</figure>

*Chứng minh.* Nếu $H$ là trực tâm $\triangle ABC$ thì $\triangle BEH \sim \triangle CEA$, suy ra $EA \cdot EB = EH \cdot EC$. Đảo lại, $\dfrac{EA}{EH} = \dfrac{EC}{EB} \Rightarrow \triangle BEH \sim \triangle CEA \Rightarrow \widehat{EHB} = \widehat{A} \Rightarrow \widehat{ADB} = 90^\circ$ hay $BD$ là đường cao, do đó $H$ là trực tâm của $\triangle ABC$.

**Cách 1.** Gọi $H$ là trung điểm $BC$, $K = CD \cap AH$, $I = DE \cap AH$, $DG = \dfrac{2}{3}DE \Rightarrow DI = \dfrac{1}{2}DE \Rightarrow DI = \dfrac{3}{4}DG$ hay $IG = \dfrac{1}{3}ID$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 61 Cách 1">
</figure>

$AK = \dfrac{2}{3}AH, AI = \dfrac{1}{2}AH \Rightarrow AI = \dfrac{3}{4}AK$ hay $IK = \dfrac{1}{3}IA$ (2). Từ (1) và (2) có:
$$\dfrac{IG}{IK} = \dfrac{ID}{IA} = \dfrac{IO}{ID} \Rightarrow IG \cdot ID = IO \cdot IK.$$
Vậy theo bổ đề, $O$ là trực tâm của tam giác $DKG$ hay $OG \perp DK$.

**Cách 2.** Gọi $M$ là trung điểm của $AK$, ta có $IM = \dfrac{1}{3}IA, IG = \dfrac{1}{3}IE \Rightarrow \dfrac{IM}{IG} = \dfrac{IA}{IE} = \dfrac{IE}{IO} \Rightarrow IM \cdot IO = IE \cdot IG$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 61 Cách 2">
</figure>

Từ bổ đề có $G$ là trực tâm của tam giác $EOM$ hay $OG \perp EM$. Mà $EM \parallel CK$ dẫn đến $OG \perp CK$.

**Cách 3.** Gọi $P$ là điểm thuộc $IH$ sao cho $IP = 3IO$, ta có:
$$IP = 3IO,\ IK = \dfrac{1}{3}IA \Rightarrow IP \cdot IK = IO \cdot IA = ID^2 = ID \cdot IE.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 61 Cách 3">
</figure>

Từ bổ đề có $K$ là trực tâm của tam giác $DEP$, suy ra $DK \perp PE$. Mà $PE \parallel OG$ suy ra $OG \perp CD$.

**Cách 4.** Gọi $M$ là giao điểm của tia $OG$ với đường thẳng qua $C$ vuông góc với $BC$; $N$ là giao điểm của $DE$ và $MC$, ta có $IA = CN$, $DI = IE = EN$, $DN = 9IG$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 61 Cách 4">
</figure>

Do $MN \parallel OI$ nên:
$$\dfrac{NM}{IO} = \dfrac{NG}{IG} \Rightarrow \dfrac{NM \cdot NC}{IO \cdot IA} = \dfrac{NG}{IG} \Rightarrow \dfrac{NM \cdot NC}{IE^2} = \dfrac{NG}{IG} \Rightarrow NM \cdot NC = \dfrac{IE^2 \cdot NG}{IG} = \dfrac{\left(\dfrac{ND}{3}\right)^2 \cdot NG}{IG} = ND \cdot NG.$$
Vậy theo bổ đề $G$ là trực tâm của tam giác $DCM$ dẫn đến $OG \perp DC$.

**Cách 5.** Gọi $M$ là giao điểm của $OG$ và $BC$, ta có $\dfrac{HM}{IG} = \dfrac{HO}{IO}$, $\dfrac{HC}{ID} = \dfrac{HK}{IK}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-5.svg' | relative_url }}" alt="Hình vẽ Bài toán 61 Cách 5">
</figure>

Nhân theo vế hai đẳng thức trên ta được $\dfrac{HM \cdot HC}{IG \cdot ID} = \dfrac{HO \cdot HK}{IO \cdot IK}$ (1). Mặt khác, $IG = \dfrac{1}{3}ID, IK = \dfrac{1}{3}IA \Rightarrow \dfrac{IG}{IK} = \dfrac{ID}{IA} = \dfrac{IO}{ID} \Rightarrow IG \cdot ID = IO \cdot IK$ (2). Từ (1) và (2) suy ra $MH \cdot MC = HO \cdot HK$. Vậy theo bổ đề $K$ là trực tâm của tam giác $OMC$ suy ra $CK \perp OM$ hay $GO \perp CD$.

**Cách 6.** Từ $EG = \dfrac{1}{3}ED, AK = \dfrac{2}{3}AH \Rightarrow \dfrac{EG}{AK} = \dfrac{1}{2}\dfrac{ED}{AH} = \dfrac{EI}{AH} = \dfrac{EI}{2AI} = \dfrac{EO}{2EA} = \dfrac{EO}{AC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-6.svg' | relative_url }}" alt="Hình vẽ Bài toán 61 Cách 6">
</figure>

$\triangle OEG$ và $\triangle CAK$ có $\dfrac{EG}{AK} = \dfrac{EO}{AC}, \widehat{OEG} = \widehat{CAK} \Rightarrow \triangle OEG \sim \triangle CAK \Rightarrow \widehat{GOE} = \widehat{KCA} \Rightarrow OG \perp CD$.

**Cách 7.** Chứng minh $\overrightarrow{OG} \cdot \overrightarrow{CD} = 0$. Ta có $\overrightarrow{OG} \cdot \overrightarrow{CD} = (\overrightarrow{AG} - \overrightarrow{AO})(\overrightarrow{AD} - \overrightarrow{AC})$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-7.svg' | relative_url }}" alt="Hình vẽ Bài toán 61 Cách 7">
</figure>

Vì $G$ là trọng tâm tam giác $ACD$ nên $\overrightarrow{AG} = \dfrac{1}{3}(\overrightarrow{AC} + \overrightarrow{AD})$. Do đó:
$$\overrightarrow{OG} \cdot \overrightarrow{CD} = \left[\dfrac{1}{3}(\overrightarrow{AC} + \overrightarrow{AD}) - \overrightarrow{AO}\right](\overrightarrow{AD} - \overrightarrow{AC}) = \dfrac{1}{3}(AD^2 - AC^2) - \overrightarrow{AO} \cdot \overrightarrow{AD} + \overrightarrow{AO} \cdot \overrightarrow{AC} \quad (1).$$

Theo công thức hình chiếu ta lại có $\overrightarrow{AO} \cdot \overrightarrow{AD} = AD^2$ (2) và $\overrightarrow{AO} \cdot \overrightarrow{AC} = \overrightarrow{AE} \cdot \overrightarrow{AC} = \dfrac{1}{2}\overrightarrow{AC} \cdot \overrightarrow{AC} = \dfrac{1}{2}AC^2$ (3).

Từ (1), (2), (3) suy ra $\overrightarrow{OG} \cdot \overrightarrow{CD} = \dfrac{1}{3}(AD^2 - AC^2) - AD^2 + \dfrac{1}{2}AC^2 = \dfrac{1}{6}(AC^2 - 4AD^2) = 0$.

**Cách 8.** Không mất tính tổng quát, ta chọn hệ trục tọa độ như hình vẽ với $H(0; 0)$, $B(-1; 0)$, $C(1; 0)$, $A(0; a)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/541/figures/fig-10-8.svg' | relative_url }}" alt="Hình vẽ Bài toán 61 Cách 8: Hệ trục tọa độ Oxy">
</figure>

Do $D$ là trung điểm $AB$ nên $D\left(-\dfrac{1}{2}; \dfrac{a}{2}\right)$; $G$ là trọng tâm $\triangle ADC$ nên:
$$\begin{cases} x_G = \dfrac{x_A + x_C + x_D}{3} = \dfrac{1}{6} \\ y_G = \dfrac{y_A + y_C + y_D}{3} = \dfrac{a}{3} \end{cases} \Rightarrow G\left(\dfrac{1}{6}; \dfrac{a}{3}\right).$$

Đường thẳng $DO$ nhận $\overrightarrow{AB}(-1; -a)$ làm vectơ pháp tuyến có phương trình:
$$1 \cdot \left(x + \dfrac{1}{2}\right) + a\left(y - \dfrac{a}{2}\right) = 0 \Leftrightarrow 2x + 2ay + 1 - a^2 = 0.$$

Vì $O = DO \cap Oy$ nên tọa độ điểm $O$ là nghiệm của hệ $\begin{cases} x = 0 \\ 2x + 2ay + 1 - a^2 = 0 \end{cases} \Rightarrow \begin{cases} x = 0 \\ y = \dfrac{a^2 - 1}{2a} \end{cases}$.

Vậy $O\left(0; \dfrac{a^2 - 1}{2a}\right)$. Ta có $\overrightarrow{GO} = \left(-\dfrac{1}{6}; -\dfrac{1}{2a}\right)$; $\overrightarrow{CD} = \left(-\dfrac{3}{2}; \dfrac{a}{2}\right) \Rightarrow \overrightarrow{GO} \cdot \overrightarrow{CD} = \dfrac{1}{4} - \dfrac{1}{4} = 0 \Rightarrow GO \perp CD$.

**Trần Thanh Hưng** *(GV THCS Võ Trứ, Tuy An, Phú Yên)*

*Nhận xét.* Ngoài 8 cách giải trên, Tòa soạn nhận được lời giải của bạn Trần Thị Thanh Thư (Thừa Thiên Huế) và Nguyễn Hùng Cường (Bình Định). — **Lê Mai (Hà Nội)**

## Đề bài toán 63

*Mời các bạn gửi lời giải BÀI TOÁN 63 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.8.2022.*

**BÀI TOÁN 63.** *Giải phương trình*
$$4x + 1 - \sqrt{3x^2 + 7x} - 2\sqrt{3x - 1} = 0.$$
**Nguyễn Văn Xá** *(GV THPT Yên Phong số 2, Bắc Ninh)*
