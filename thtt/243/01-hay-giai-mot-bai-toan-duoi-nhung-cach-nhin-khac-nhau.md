---
layout: thtt_article
title: "Hãy giải một bài toán dưới những cách nhìn khác nhau"
slug: "01-hay-giai-mot-bai-toan-duoi-nhung-cach-nhin-khac-nhau"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Minh Thông (Vĩnh Phúc)"
issue: 243
month: "09"
year: 1997
magazine_pages: "1, 8"
pages: "1, 8"
lang: vi
permalink: /thtt/243/01-hay-giai-mot-bai-toan-duoi-nhung-cach-nhin-khac-nhau/
---

Ở một kì thi toán 9, trong đề ra có bài toán sau:

> "Cho hình chữ nhật tạo bởi 3 hình vuông bằng nhau, xếp kề nhau như hình vẽ. Chứng minh $\alpha + \beta = 45^\circ$."

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-de-bai.svg' | relative_url }}" alt="Hình chữ nhật tạo bởi 3 hình vuông bằng nhau với hai góc alpha và beta">
  <figcaption>Hình đề bài</figcaption>
</figure>

Nếu biết khai thác bài toán với những góc độ khác nhau ta sẽ có nhiều cách giải. Dưới đây là một số cách với chú ý rằng các hình vuông được vẽ thêm đều bằng hình vuông đã cho.

## Cách 1

### 1.1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-cach-1-1.svg' | relative_url }}" alt="Cách 1.1: ghép thêm hình vuông phía trên tạo tam giác ADC vuông cân">
  <figcaption>Hình 1.1</figcaption>
</figure>

Ta có $\triangle AED = \triangle DKC = \triangle AFB$ (c.g.c), suy ra $\widehat{D}_1 = \widehat{C}_1 = \alpha$, $DA = DC$ và:
$$\widehat{D} = \widehat{D}_1 + \widehat{D}_2 = \widehat{C}_1 + \widehat{D}_2 = 90^\circ.$$

Vậy $\triangle ADC$ vuông cân và $\alpha + \beta = \widehat{C}_1 + \beta = 45^\circ$.

### 1.2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-cach-1-2.svg' | relative_url }}" alt="Cách 1.2: ghép thêm hình vuông ở góc trên trái tạo tam giác DAB vuông cân">
  <figcaption>Hình 1.2</figcaption>
</figure>

- $\widehat{B}_1 = \beta$ (bản in gốc ghi nhầm là $\widehat{D}_1 = \beta$, thực chất $\widehat{B}_1 = \beta$).
- $\triangle DAB$ vuông cân tại $A \Rightarrow \alpha + \beta = \alpha + \widehat{B}_1 = 45^\circ$.

### 1.3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-cach-1-3.svg' | relative_url }}" alt="Cách 1.3: ghép thêm hình vuông phía dưới phải tạo tam giác ACD vuông cân">
  <figcaption>Hình 1.3</figcaption>
</figure>

- $\widehat{C}_1 = \alpha$.
- $\triangle ACD$ vuông cân tại $D$ (bản in gốc ghi nhầm là $\triangle ABC$ vuông cân) $\Rightarrow \widehat{ACD} = 45^\circ$.
- Vậy $\alpha + \beta = \widehat{C}_1 + \beta = 45^\circ$.

### 1.4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-cach-1-4.svg' | relative_url }}" alt="Cách 1.4: ghép thêm 2 hình vuông phía dưới trái tạo tam giác BAD vuông cân">
  <figcaption>Hình 1.4</figcaption>
</figure>

- $\widehat{B}_1 = \beta$.
- $\triangle BAD$ vuông cân tại $A \Rightarrow \widehat{ABD} = 45^\circ$.
- Vậy $\alpha + \beta = \alpha + \widehat{B}_1 = 45^\circ$.

## Cách 2

### 2.1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-cach-2-1.svg' | relative_url }}" alt="Cách 2.1: tam giác ADB đồng dạng tam giác CDA">
  <figcaption>Hình 2.1</figcaption>
</figure>

Ta có $\triangle ADB \sim \triangle CDA$ vì $\widehat{ADB}$ chung và $\dfrac{AD}{CD} = \dfrac{\sqrt{2}}{2} = \dfrac{DB}{DA}$. Vậy $\widehat{DAB} = \widehat{DCA} = \beta$.

Do đó:
$$\alpha + \beta = \alpha + \widehat{DAB} = \widehat{D}_1 = 45^\circ.$$

### 2.2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-cach-2-2.svg' | relative_url }}" alt="Cách 2.2: tam giác ADB đồng dạng tam giác AKC">
  <figcaption>Hình 2.2</figcaption>
</figure>

Ta có $\triangle ADB \sim \triangle AKC$ vì $\widehat{ADB} = \widehat{AKC} = 135^\circ$ và $\dfrac{AD}{AK} = \dfrac{\sqrt{2}}{2} = \dfrac{DB}{KC}$. Suy ra $\alpha = \widehat{KCA}$.

Vậy $\alpha + \beta = \widehat{KCA} + \beta = 45^\circ$.

## Cách 3

### 3.1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-cach-3-1.svg' | relative_url }}" alt="Cách 3.1: hình bình hành ADCK có AC cắt DK tại O">
  <figcaption>Hình 3.1</figcaption>
</figure>

$ADCK$ là hình bình hành nên $AC$ cắt $DK$ tại $O$ (trung điểm của mỗi đường).

Ta có:
$$\operatorname{tg} \alpha = \frac{1}{2} = \operatorname{tg} \widehat{C}_1 \implies \alpha = \widehat{C}_1 \quad (\text{ở đây } 0^\circ < \alpha, \widehat{C}_1 < 45^\circ).$$

Vậy $\alpha + \beta = \widehat{C}_1 + \beta = 45^\circ$.

### 3.2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-cach-3-2.svg' | relative_url }}" alt="Cách 3.2: dùng tg beta = 1/3 = tg B1">
  <figcaption>Hình 3.2</figcaption>
</figure>

Ta có:
$$\operatorname{tg} \beta = \frac{1}{3} = \operatorname{tg} \widehat{B}_1 \implies \beta = \widehat{B}_1 \quad (0^\circ < \beta, \widehat{B}_1 < 45^\circ).$$

Vậy $\alpha + \beta = \alpha + \widehat{B}_1 = 45^\circ$.

## Bài toán tổng quát

Cuối cùng, cần nói thêm rằng ở mỗi cách giải trên ta còn có thể nêu thêm một số lời giải khác nữa và khai thác các cách giải trên ta nêu ra bài toán tổng quát sau:

> "Cho hình chữ nhật tạo bởi $(2m+1) \times (2n+1)$ (với $n > m$) hình vuông bằng nhau xếp kề nhau như hình vẽ. Chứng minh rằng:
> $$\widehat{OA_{n+m+1}B_{n-m}} + \widehat{OA_{2n+1}B_{2m+1}} = 45^\circ.$$"

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-01-tong-quat.svg' | relative_url }}" alt="Lưới hình chữ nhật (2m+1) x (2n+1) cho bài toán tổng quát">
  <figcaption>Hình bài toán tổng quát</figcaption>
</figure>

Bài toán xét ở trên chỉ là trường hợp riêng: $n = 1, m = 0$.
