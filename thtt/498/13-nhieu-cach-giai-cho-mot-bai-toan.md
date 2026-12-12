---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 19 & Bài toán 21)"
slug: 13-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Thái Nhật Phượng, Lê Mai & Trần Xuân Đáng"
issue: 498
month: "12"
year: 2018
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/498/13-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 19

*Cho tam giác $ABC$ có $\widehat{ABC} = 45^\circ,\; \widehat{ACB} = 30^\circ$. $M$ là trung điểm của $AC$. Tính $\widehat{AMB}$.*

### Cách 1. Vẽ yếu tố phụ để đưa $\widehat{AMB}$ thành hiệu hoặc tổng của hai góc

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-21-ncg-cach1.svg' | relative_url }}" alt="Hình vẽ Cách 1 Bài toán 19">
</figure>

**Lời giải.** Kẻ $AH \perp BC$, vì $\widehat{ABC} = 45^\circ$ nên $\triangle AHB$ vuông cân $\Rightarrow HA = HB$. Ta có $MH = MA = MC = \dfrac{AC}{2} \Rightarrow \widehat{MHC} = \widehat{MCH} = 30^\circ$.

Mặt khác $\widehat{HAC} = 90^\circ - \widehat{C} = 60^\circ$, do đó $\triangle HAM$ đều $\Rightarrow HM = HA = HB \Rightarrow \triangle BHM$ cân tại $H$. Suy ra $\widehat{HBM} = \widehat{HMB} = \widehat{MHC} : 2 = 30^\circ : 2 = 15^\circ$. Từ đó $\widehat{AMB} = \widehat{AMH} - \widehat{HMB} = 60^\circ - 15^\circ = 45^\circ$ (hoặc $\widehat{AMB} = \widehat{MBC} + \widehat{C} = 15^\circ + 30^\circ = 45^\circ$).

### Cách 2. Vẽ yếu tố phụ để tạo ra $\widehat{AMB}$ là góc của một tam giác vuông cân

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-22-ncg-cach2.svg' | relative_url }}" alt="Hình vẽ Cách 2 Bài toán 19">
</figure>

**Lời giải.** Vẽ $AH \perp BC,\; BK \perp AC$. Theo cách 1 ta có $HB = MC = a,\; AC = 2a,\; HC = a\sqrt{3} \Rightarrow BC = (\sqrt{3} + 1)a$,

$$BK = \dfrac{BC}{2} = \dfrac{(\sqrt{3} + 1)a}{2}, \qquad CK = \dfrac{BC\sqrt{3}}{2} = \dfrac{(3 + \sqrt{3})a}{2},$$

$$MK = CK - CM = \dfrac{(3 + \sqrt{3})a}{2} - a = \dfrac{(\sqrt{3} + 1)a}{2} = BK.$$

Từ đó $\triangle BKM$ vuông cân $\Rightarrow \widehat{AMB} = 45^\circ$.

### Cách 3. Vẽ thêm yếu tố phụ để chứng minh $\widehat{AMB}$ bằng nửa góc vuông

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-23-ncg-cach3.svg' | relative_url }}" alt="Hình vẽ Cách 3 Bài toán 19">
</figure>

**Lời giải.** Kẻ $AH \perp BC$, vẽ $\triangle ABD$ đều ($A$ và $D$ khác phía đối với $BC$) thì $AD = AB = AH\sqrt{2} = \dfrac{AC\sqrt{2}}{2}$, kết hợp với $\widehat{DAC} = 105^\circ - 60^\circ = 45^\circ$ thì thấy $\triangle ADC$ vuông cân $\Rightarrow MA = MD$, mà $BA = BD$ nên $A$ và $D$ đối xứng nhau qua $BM \Rightarrow \widehat{AMB} = \dfrac{\widehat{AMD}}{2} = \dfrac{90^\circ}{2} = 45^\circ$.

*Ghi chú:* 1) Thay vì vẽ $\triangle ABD$ đều, có thể vẽ $\triangle ADC$ vuông cân tại $D$, từ đó suy ra $\triangle ABD$ đều. 2) Gọi $I$ là trung điểm của $AD$ thì $IM \parallel DC$ và $BI \parallel DC$ (cùng $\perp AD$) nên $B, I, M$ thẳng hàng, do đó $\widehat{AMB} = \widehat{ACD} = 45^\circ$.

### Cách 4. Sử dụng tính chất đường trung tuyến và tam giác đồng dạng

**Lời giải.** Kẻ $AH \perp BC$. Từ $\triangle AHB$ vuông cân và $\triangle AHC$ nửa đều, ta có $AB^2 = 2AH^2 = \dfrac{AC^2}{2} = AC\cdot AM \Rightarrow \dfrac{AM}{AB} = \dfrac{AB}{AC}$.

Theo công thức đường trung tuyến:

$$MB^2 = \dfrac{AB^2 + BC^2}{2} - \dfrac{AC^2}{4} = \dfrac{BC^2}{2} = \dfrac{BA^2}{AC^2}\cdot CB^2 \Rightarrow \dfrac{MB}{BC} = \dfrac{AB}{AC} = \dfrac{AM}{AB}.$$

Do đó $\triangle AMB \backsim \triangle ABC$ (c.g.c) $\Rightarrow \widehat{AMB} = \widehat{ABC} = 45^\circ$.

### Cách 5. Phương pháp bài toán ngược

**Lời giải.** Lấy $M' \in AC$ sao cho $\widehat{ABM'} = 30^\circ$. Kẻ $AH \perp BC$. Ta có $\triangle AM'B \backsim \triangle ABC$ (g.g) $\Rightarrow \dfrac{AM'}{AB} = \dfrac{AB}{AC} \Rightarrow AM'\cdot AC = AB^2 = 2AH^2 = \dfrac{AC^2}{2} \Rightarrow AM' = \dfrac{AC}{2} = AM \Rightarrow M \equiv M'$. Do đó $\widehat{AMB} = 180^\circ - 105^\circ - 30^\circ = 45^\circ$.

### Cách 6. Sử dụng bài toán ngược theo cách khác

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-24-ncg-cach6.svg' | relative_url }}" alt="Hình vẽ Cách 6 Bài toán 19">
</figure>

**Lời giải.** Lấy $M' \in AC$ sao cho $\widehat{ABM'} = 30^\circ \Rightarrow \widehat{AM'B} = 45^\circ$. Kẻ $AH \perp BC,\; AK \perp BM'$. Từ các tam giác vuông cân $AHB, AKM'$ và các tam giác nửa đều $AHC, AKB$ ta có $AB = AH\sqrt{2} = \dfrac{\sqrt{2}\cdot AC}{2}$ và $AB = 2AK = \sqrt{2}\cdot AM'$. Do đó $AM' = \dfrac{AC}{2} = AM \Rightarrow M \equiv M' \Rightarrow \widehat{AMB} = 45^\circ$.

### Cách 7. Sử dụng công thức côsin

**Lời giải.** Theo cách 4 có $AB^2 = \dfrac{AC^2}{2},\; MB^2 = \dfrac{BC^2}{2}$. Từ đó

$$BC = BH + HC = \dfrac{AB}{\sqrt{2}} + \dfrac{\sqrt{3}\cdot AC}{2} = \dfrac{\sqrt{3} + 1}{2}\cdot AC \Rightarrow MB = \dfrac{BC}{\sqrt{2}} = \dfrac{\sqrt{3} + 1}{2\sqrt{2}}\cdot AC.$$

Áp dụng định lý côsin trong $\triangle AMB$:

$$\cos\widehat{AMB} = \dfrac{MA^2 + MB^2 - AB^2}{2MA\cdot MB} = \dfrac{\dfrac{AC^2}{4} + \dfrac{2 + \sqrt{3}}{4}AC^2 - \dfrac{AC^2}{2}}{AC\cdot\dfrac{\sqrt{3} + 1}{2\sqrt{2}}AC} = \dfrac{\sqrt{3} + 1}{\sqrt{2}(\sqrt{3} + 1)} = \dfrac{1}{\sqrt{2}}.$$

Suy ra $\widehat{AMB} = 45^\circ$.

### Cách 8. Tính $\tan\widehat{MBC}$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/498/figures/hinh-25-ncg-cach8.svg' | relative_url }}" alt="Hình vẽ Cách 8 và Cách 9 Bài toán 19">
</figure>

**Lời giải.** Kẻ $AH \perp BC,\; MK \perp BC$. Đặt $HA = HB = a$, ta có $MK = \dfrac{AH}{2} = \dfrac{a}{2},\; HK = \dfrac{HC}{2} = \dfrac{a\sqrt{3}}{2}$, nên $BK = BH + HK = \dfrac{(2 + \sqrt{3})a}{2}$. Do đó

$$\tan\widehat{MBK} = \dfrac{MK}{BK} = \dfrac{1}{2 + \sqrt{3}} = 2 - \sqrt{3} \Rightarrow \widehat{MBK} = 15^\circ \Rightarrow \widehat{AMB} = 45^\circ.$$

### Cách 9. Sử dụng phương pháp tọa độ

**Lời giải.** Chọn hệ trục tọa độ với gốc $O \equiv H$ sao cho $A(0; m),\; B(-m; 0),\; C(m\sqrt{3}; 0)$ ($m > 0$). Suy ra $M\left(\dfrac{\sqrt{3}m}{2}; \dfrac{m}{2}\right)$. Hệ số góc của đường thẳng $BM$ là

$$\tan\widehat{MBC} = \dfrac{y_M - y_B}{x_M - x_B} = \dfrac{\dfrac{m}{2}}{\dfrac{\sqrt{3}}{2}m + m} = \dfrac{1}{2 + \sqrt{3}} = 2 - \sqrt{3} \Rightarrow \widehat{MBC} = 15^\circ \Rightarrow \widehat{AMB} = 45^\circ.$$

*Thái Nhật Phượng (GV THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*

*Nhận xét.* Ngoài 9 cách giải của tác giả Thái Nhật Phượng, Tòa soạn còn nhận được nhiều cách giải khác từ bạn đọc ở Điện Biên, Nghệ An, Quảng Trị, Quảng Ngãi. — *Lê Mai (Hà Nội)*

## Bài toán 21 *(Đề ra kỳ này — gửi lời giải trước ngày 31.1.2019)*

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$, $AB < AC$. Các tiếp tuyến của đường tròn $(O)$ tại $B$ và $C$ cắt nhau ở $P$. Gọi $M$ là trung điểm của đoạn thẳng $BC$. Chứng minh rằng $\widehat{BAP} = \widehat{CAM}$.*

*Trần Xuân Đáng (5/7/136 Phan Đình Phùng, TP. Nam Định)*
