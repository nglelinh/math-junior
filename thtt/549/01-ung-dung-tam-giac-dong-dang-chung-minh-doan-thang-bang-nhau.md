---
layout: thtt_article
title: "Ứng dụng tam giác đồng dạng để chứng minh các đoạn thẳng bằng nhau"
slug: "01-ung-dung-tam-giac-dong-dang-chung-minh-doan-thang-bang-nhau"
section: "Dành cho Trung học Cơ sở"
author: "Đặng Văn Biểu (GV THCS Đặng Xá, Gia Lâm, Hà Nội)"
issue: 549
month: 3
year: 2023
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/549/01-ung-dung-tam-giac-dong-dang-chung-minh-doan-thang-bang-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Để chứng minh hai đoạn thẳng có độ dài bằng nhau, ta thường nghĩ đến việc chứng minh hai tam giác bằng nhau, đưa về các cạnh đối của hình bình hành, sử dụng tính chất về đường chéo của hình thang cân, hình chữ nhật, tia phân giác của góc, ... Tuy nhiên một hướng chứng minh mà ít khi chúng ta nghĩ đến là dùng ... tam giác đồng dạng!

Sở dĩ như vậy là do hai tam giác đồng dạng với nhau ta chỉ suy ra các cặp góc tương ứng bằng nhau mà không trực tiếp suy ra các cạnh tương ứng bằng nhau. Tuy nhiên nếu biết kết hợp biến đổi một cách khéo léo, từ tỉ số độ dài các đoạn thẳng hoặc tích độ dài các đoạn thẳng bằng nhau ta có thể dẫn tới độ dài các đoạn thẳng bằng nhau. Sau đây xin nêu một số hướng biến đổi hay gặp.

### 1. Hướng 1

Để chứng minh $a = b$, ta có thể chứng minh:
$$\begin{cases} a^2 = cd \\ b^2 = ef \\ cd = ef. \end{cases}$$

**Thí dụ 1 (lớp 8).** *Cho tam giác nhọn $ABC$ có các đường cao $BD$, $CE$. Trên các đoạn $BD$, $CE$ lần lượt lấy các điểm $M$, $N$ sao cho $\widehat{AMC} = \widehat{ANB} = 90^\circ$. Chứng minh rằng $AM = AN$.*

**Hướng dẫn.** Sử dụng tam giác đồng dạng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-01-1.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 1: Tam giác ABC với đường cao BD, CE và điểm M, N">
</figure>

- Chứng minh: $AM^2 = AD \cdot AC$, $AN^2 = AE \cdot AB$.
- Chứng minh: $AD \cdot AC = AE \cdot AB$.
- Suy ra: $AM = AN$.

**Thí dụ 2 (lớp 9).** *Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ và $B$. Vẽ tiếp tuyến chung $CD$ của 2 đường tròn ($C \in (O)$, $D \in (O')$). Đường thẳng $AB$ cắt $CD$ tại $M$. Chứng minh rằng $MC = MD$.*

**Hướng dẫn.** Sử dụng tam giác đồng dạng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-01-2.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 2: Hai đường tròn (O) và (O') cắt nhau tại A, B và tiếp tuyến chung CD">
</figure>

- Chứng minh: $\triangle MDA \sim \triangle MBD \Rightarrow MD^2 = MA \cdot MB$.
- Chứng minh: $\triangle MCA \sim \triangle MBC \Rightarrow MC^2 = MA \cdot MB$.
- Suy ra: $MD = MC$.

### 2. Hướng 2

Để chứng minh $a = b$, ta có thể chứng minh:
$$\begin{cases} \dfrac{a}{x} = \dfrac{b}{c} \\ \dfrac{b}{x} = \dfrac{d}{e} \\ \dfrac{b}{c} = \dfrac{d}{e}. \end{cases}$$

**Thí dụ 3 (lớp 8).** *Cho tam giác $ABC$, lấy các điểm $D$, $E$ lần lượt trên $AC$, $AB$ sao cho $\dfrac{AE}{BE} = \dfrac{AD}{DC}$. $BD$ cắt $CE$ tại $M$, $AM$ cắt $BC$ tại $I$. Chứng minh rằng $IB = IC$.*

**Hướng dẫn.** Sử dụng tam giác đồng dạng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-01-3.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 3: Tam giác ABC và đường thẳng m song song BC qua A">
</figure>

- Qua $A$ dựng đường thẳng $m \parallel BC$, $m$ cắt $BD$ và $CE$ lần lượt tại $P$ và $Q$.
- Chứng minh $\dfrac{AQ}{BC} = \dfrac{AP}{BC}$, từ đó suy ra $AP = AQ$.
- Chứng minh $\dfrac{BI}{AP} = \dfrac{CI}{AQ}$, từ đó suy ra $BI = CI$.

**Thí dụ 4 (lớp 9).** *Cho nửa đường tròn $(O)$ đường kính $AB$, trên cùng một nửa mặt phẳng bờ $AB$ vẽ các tia tiếp tuyến $Ax$, $By$ với nửa đường tròn. Từ một điểm $M$ bất kì trên nửa đường tròn vẽ tiếp tuyến thứ ba cắt $Ax$, $By$ lần lượt tại $C$, $D$. $BC$ cắt $AD$ tại $I$, $MI$ cắt $AB$ tại $H$. Chứng minh rằng $MI = IH$.*

**Hướng dẫn.** Sử dụng tam giác đồng dạng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-01-4.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 4: Nửa đường tròn (O) đường kính AB và tiếp tuyến CD">
</figure>

- Chứng minh $\dfrac{CM}{MD} = \dfrac{CI}{IB} \left(= \dfrac{CA}{DB}\right)$, từ đó suy ra $MI \parallel BD$.
- Chứng minh $\dfrac{MI}{CA} = \dfrac{DI}{DA}$, $\dfrac{IH}{CA} = \dfrac{BI}{BC}$.
- Chứng minh $\dfrac{DI}{DA} = \dfrac{BI}{BC}$, từ đó suy ra $MI = IH$.

### 3. Hướng 3: Thông qua các biến đổi tỉ số và tích số

**Thí dụ 5 (lớp 8).** *Cho tam giác $ABC$ có đường cao $AD$. Trên $AD$ lấy điểm $M$ bất kì, $BM$ cắt $AC$ tại $E$, $CM$ cắt $AB$ tại $F$. Đường thẳng qua $M$ song song với $BC$ cắt $DF$, $DE$ lần lượt tại $Q$, $N$. Chứng minh rằng $MQ = MN$.*

**Hướng dẫn.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-01-5.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 5: Tam giác ABC với đường cao AD và đường thẳng qua M song song BC">
</figure>

- $QN$ cắt $AB$, $AC$ lần lượt tại $L$, $O$.
- Chứng minh $\dfrac{MQ}{ML} = \dfrac{CD}{CB}$, $\dfrac{MN}{MO} = \dfrac{BD}{BC}$.
- Suy ra $\dfrac{MQ}{ML} : \dfrac{MN}{MO} = \dfrac{CD}{BD}$ hay $\dfrac{MQ}{MN} \cdot \dfrac{MO}{ML} = \dfrac{CD}{BD}$.
- Chứng minh $\dfrac{MO}{ML} = \dfrac{CD}{BD}$ để suy ra $\dfrac{MQ}{MN} = 1 \Rightarrow MQ = MN$.

**Thí dụ 6 (lớp 9).** *Cho tam giác $ABC$ ngoại tiếp đường tròn $(O; R)$. Gọi $I$ là điểm tiếp xúc của $(O)$ và cạnh $BC$, vẽ đường kính $IN$ của $(O)$, $AN$ cắt $BC$ tại $K$. Chứng minh rằng $BI = CK$.*

**Hướng dẫn.** Qua $N$ kẻ đường thẳng song song với $BC$ cắt $AB$, $AC$ thứ tự tại $D$ và $E$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-01-6.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 6: Tam giác ABC ngoại tiếp đường tròn (O; R)">
</figure>

- Chứng minh: $DN \cdot BI = R^2$.
- Chứng minh: $CI \cdot NE = R^2$, từ đó suy ra:
  $$\frac{DN}{NE} = \frac{CI}{BI}.$$
- Chứng minh: $\dfrac{DN}{NE} = \dfrac{BK}{CK}$.
- Suy ra $\dfrac{CI}{BI} = \dfrac{BK}{CK} \Rightarrow \dfrac{BI + CI}{BI} = \dfrac{BK + CK}{CK} \Rightarrow BI = CK$.

**Thí dụ 7 (lớp 8).** *Cho tam giác $ABC$ có đường trung tuyến $AD$, đường phân giác $CE$, đường cao $BH$ đồng quy. Vẽ $AK \perp BC$ ($K \in BC$). Chứng minh rằng $AH = CK$.*

**Hướng dẫn.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-01-7.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 7: Tam giác ABC có trung tuyến AD, phân giác CE, đường cao BH đồng quy">
</figure>

- Qua $A$ vẽ $MN \parallel BC$ ($M \in CE$, $N \in BH$).
- Chứng minh: $\dfrac{AN}{BD} = \dfrac{AM}{CD} \Rightarrow AM = AN$.
- Chứng minh: $\dfrac{AH}{HC} = \dfrac{AN}{BC}$, $\dfrac{AE}{EB} = \dfrac{AM}{BC}$, từ đó suy ra $\dfrac{AH}{HC} = \dfrac{AE}{EB}$.
- Chứng minh: $\dfrac{AE}{EB} = \dfrac{AC}{BC}$ (tính chất đường phân giác) $\Rightarrow AH \cdot BC = AC \cdot HC$ (1).
- Chứng minh: $\triangle CAK \sim \triangle CBH \Rightarrow CH \cdot CA = CK \cdot CB$ (2).
- Từ (1) và (2) suy ra: $CK = AH$.

**Thí dụ 8 (lớp 9).** *Cho đường tròn $(I)$ nội tiếp $\triangle ABC$. Gọi $D$, $E$, $F$ lần lượt là điểm tiếp xúc của các cạnh $BC$, $AB$, $CA$ với $(I)$. Đường thẳng qua $E$ song song với $BC$ cắt $AD$, $DF$ lần lượt tại $M$, $N$. Chứng minh rằng $EM = MN$.*

**Hướng dẫn.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/549/figures/fig-01-8.svg' | relative_url }}" alt="Hình vẽ minh họa Thí dụ 8: Đường tròn (I) nội tiếp tam giác ABC">
</figure>

- Vẽ $AG \parallel BC$ ($G \in DF$).
- Chứng minh: $AG = AE\ (= AF)$ (1).
- Chứng minh:
  $$MN = \frac{MD}{AD} \cdot AG = \frac{BE}{AB} \cdot AG = \frac{BD}{AB} \cdot AG \quad (2).$$
- Chứng minh: $\triangle ABD \sim \triangle AEM \Rightarrow EM = \dfrac{BD}{AB} \cdot AE$ (3).
- Từ (1), (2), (3) suy ra $MN = EM$.

Các bạn hãy vận dụng các biến đổi theo hướng trên để giải các bài tập sau đây nhé:

**Bài tập 1 (lớp 8).** Cho tam giác $ABC$, các đường cao $BD$, $CE$. Gọi $I$ là trung điểm của $BC$, qua $A$ kẻ đường thẳng vuông góc với $AI$ cắt $BD$ tại $M$ và cắt $CE$ tại $N$. Chứng minh rằng $AM = AN$.

**Bài tập 2 (lớp 9).** Cho tam giác $ABC$ ($AB < AC$) nội tiếp đường tròn $(O)$. Kẻ đường kính $AD$ của $(O)$, tiếp tuyến của $(O)$ tại $D$ cắt $BC$ tại $S$. Đường thẳng $SO$ cắt $AB$, $AC$ lần lượt tại $M$, $N$. Chứng minh rằng $OM = ON$.
