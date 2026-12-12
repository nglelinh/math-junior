---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 44, Bài toán 46 & Giải trí toán học"
slug: "13-nhieu-cach-giai-cho-mot-bai-toan-44"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Quang Nam, Lê Mai, Nguyễn Đức Tán & Đào Tam"
issue: 523
month: 1
year: 2021
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/523/13-nhieu-cach-giai-cho-mot-bai-toan-44/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

**Bài toán 44.** *Cho tam giác đều $ABC$ nội tiếp đường tròn $(O, R)$, $M$ là điểm bất kì trên cung nhỏ $BC$. Chứng minh rằng: $MA = MB + MC$.*

## Hướng 1: Tiếp cận theo kiến thức THCS

### Cách 1

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-13-1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 44">
</figure>

Trên cạnh $MA$ lấy điểm $I$ sao cho $MI = MB$ (1). Vì $\widehat{BMA} = \widehat{BCA} = 60^\circ \Rightarrow \triangle MBI$ đều.

Xét $\triangle ABI$ và $\triangle CBM$ có:
$$\widehat{ABI} = \widehat{CBM} = 60^\circ - \widehat{IBC}, \qquad AB = BC, \qquad BI = BM$$
$$\Rightarrow \triangle ABI = \triangle CBM \text{ (c.g.c)} \Rightarrow AI = MC \quad (2).$$

Từ (1) và (2) suy ra $MA = MI + IA = MB + MC$.

### Cách 2

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-13-2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài toán 44">
</figure>

Trên tia đối của tia $BM$ lấy điểm $D$ sao cho $BD = MC$. Xét hai tam giác $\triangle ACM$ và $\triangle ABD$ có:
$$AC = AB, \qquad MC = BD, \qquad \widehat{ACM} = 60^\circ + \widehat{BCM};$$
$$\widehat{ABD} = \widehat{BAM} + \widehat{AMB} = \widehat{BCM} + \widehat{ACB} = \widehat{BCM} + 60^\circ \Rightarrow \widehat{ACM} = \widehat{ABD}$$
$$\Rightarrow \triangle ACM = \triangle ABD \Rightarrow AM = AD.$$

Tam giác $\triangle ADM$ cân tại $A$ và có $\widehat{AMD} = 60^\circ \Rightarrow \triangle ADM$ đều $\Rightarrow MA = MD$.

Vậy $MA = MD = MB + BD = MB + MC$.

### Cách 3

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-13-3.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 44">
</figure>

Trên tia đối của tia $MB$ lấy điểm $D$ sao cho $MD = MC$. Khi đó $\triangle MCD$ là tam giác đều, suy ra $MC = CD$. Xét hai tam giác $\triangle ACM, \triangle BCD$ có:
$$AC = BC, \qquad MC = CD, \qquad \widehat{ACM} = 60^\circ + \widehat{BCM} = \widehat{BCD}$$
$$\Rightarrow \triangle ACM = \triangle BCD \text{ (c.g.c)} \Rightarrow MA = BD.$$

Vậy $MA = BD = MB + MD = MB + MC$.

## Hướng 2: Tiếp cận theo kiến thức THPT

### Cách 4

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/figures/fig-13-4.svg' | relative_url }}" alt="Hình vẽ Cách 4 Bài toán 44">
</figure>

Ta có:
$$R^2 = OA^2 = (\overrightarrow{MA} - \overrightarrow{MO})^2 = R^2 + MA^2 - 2\overrightarrow{MO} \cdot \overrightarrow{MA} \Rightarrow 2\overrightarrow{MO} \cdot \overrightarrow{MA} = MA^2 \Rightarrow 2\overrightarrow{MO} \cdot \frac{\overrightarrow{MA}}{MA} = MA \quad (1).$$

Tương tự:
$$2\overrightarrow{MO} \cdot \frac{\overrightarrow{MB}}{MB} = MB \quad (2); \qquad 2\overrightarrow{MO} \cdot \frac{\overrightarrow{MC}}{MC} = MC \quad (3).$$

Từ (1), (2) và (3) suy ra:
$$-MA + MB + MC = 2\overrightarrow{MO} \cdot \left(-\frac{\overrightarrow{MA}}{MA} + \frac{\overrightarrow{MB}}{MB} + \frac{\overrightarrow{MC}}{MC}\right).$$

Ta sẽ chứng minh: $-\dfrac{\overrightarrow{MA}}{MA} + \dfrac{\overrightarrow{MB}}{MB} + \dfrac{\overrightarrow{MC}}{MC} = \overrightarrow{0}$.

Thật vậy, vì $-\dfrac{\overrightarrow{MA}}{MA}, \dfrac{\overrightarrow{MB}}{MB}, \dfrac{\overrightarrow{MC}}{MC}$ là các vectơ đơn vị và đôi một tạo với nhau góc $120^\circ$ nên
$$-\frac{\overrightarrow{MA}}{MA} + \frac{\overrightarrow{MB}}{MB} + \frac{\overrightarrow{MC}}{MC} = \overrightarrow{0}.$$

Vậy $-MA + MB + MC = 0 \Leftrightarrow MA = MB + MC$.

### Cách 5

Áp dụng định lí côsin cho tam giác $\triangle MAB$ và $\triangle MAC$ ta có:
$$AB^2 = MA^2 + MB^2 - 2MA \cdot MB \cdot \cos 60^\circ = MA^2 + MB^2 - MA \cdot MB.$$

Tương tự: $AC^2 = MA^2 + MC^2 - MA \cdot MC$. Vì $AB = AC$ nên
$$MA^2 + MB^2 - MA \cdot MB = MA^2 + MC^2 - MA \cdot MC \Leftrightarrow (MB - MC)(MB + MC - MA) = 0 \quad (1).$$

- **TH1:** Nếu $MB = MC$, khi đó $M, O, A$ thẳng hàng và các tam giác $\triangle MBO, \triangle MCO$ đều $\Rightarrow MB = MC = MO \Rightarrow MA = 2MO = MB + MC$.
- **TH2:** Nếu $MB \ne MC$, khi đó $(1) \Leftrightarrow MB + MC - MA = 0 \Leftrightarrow MA = MB + MC$.

Vậy $MA = MB + MC$.

— **Nguyễn Quang Nam** *(GV THPT Quỳ Hợp 2, Nghệ An)*

*Nhận xét.* Có thể dùng định lý Ptolemy cho tứ giác nội tiếp $ABMC$ để chứng minh $MA = MB + MC$. (Các bạn đọc tại Nghệ An, Hưng Yên, Bình Định gửi cách giải tương tự.) — **Lê Mai** *(Hà Nội)*

## Bài toán 46 *(Đề ra)*

*Cho tam giác $ABC$, đường trung tuyến $BM$ và đường phân giác trong $CN$ của tam giác $ABC$ cắt nhau tại $D$. Chứng minh rằng*
$$\frac{DC}{DN} - \frac{AC}{BC} = 1.$$

— **Nguyễn Đức Tán** *(TP. Hồ Chí Minh)*

## Giải trí toán học: Mừng Xuân Tân Sửu nhớ cảnh đồng quê

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/523/photos/sec-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

*(Bài thơ xướng — Đào Tam, Giảng viên Đại học Vinh)*

> Sống khỏe, vui cười tựa nghé con  
> Bức tranh đồng ruộng cứ nguyên hồn  
> Cha cày thẳng luống còn tươi dấu  
> Mẹ cấy giăng hàng nét vẫn son  
> Ứng xử người - trâu văn hóa đẹp  
> Nhân tâm xóm - xã ánh trăng tròn  
> Mừng Tân Sửu đến hương xuân mới  
> Nhớ cảnh trâu hiền ngắm lúa non.
