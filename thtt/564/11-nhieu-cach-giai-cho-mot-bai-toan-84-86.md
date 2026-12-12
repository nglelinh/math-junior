---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 84 – Bài toán 86)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-84-86"
section: "Nhiều cách giải cho một bài toán"
author: "Bùi Anh Trang, Lê Mai, Nguyễn Đức Tấn"
issue: 564
month: 6
year: 2024
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/564/nhieu-cach-giai-cho-mot-bai-toan-84-86/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/564/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 84

**Đề bài.** Cho $\log_8 x + \log_4 y^2 = 5$ và $\log_8 y + \log_4 x^2 = 7$. Xác định giá trị của $xy$.

**A.** $128$ &emsp; **B.** $256$ &emsp; **C.** $512$ &emsp; **D.** $1024$.

**Lời giải.** Điều kiện: $x > 0, y > 0$.

### Cách 1. Áp dụng công thức biến đổi lôgarit

Ta có:

- $\log_8 x + \log_4 y^2 = 5 \Leftrightarrow \frac{\log x}{\log 8} + \frac{2\log y}{\log 4} = 5 \Leftrightarrow \frac{\log(xy^3)}{3\log 2} = 5 \Leftrightarrow \log(xy^3) = 15\log 2 \Rightarrow xy^3 = 2^{15}$ $(1)$.
- $\log_8 y + \log_4 x^2 = 7 \Leftrightarrow \frac{\log y}{\log 8} + \frac{2\log x}{\log 4} = 7 \Leftrightarrow \frac{\log(x^3 y)}{3\log 2} = 7 \Leftrightarrow \log(x^3 y) = 21\log 2 \Rightarrow x^3 y = 2^{21}$ $(2)$.

Nhân vế theo vế của $(1)$ và $(2)$ ta được $x^4 y^4 = 2^{36}$. Lấy căn bậc bốn hai vế ta được $xy = 2^9 = 512$. Chọn **C**.

### Cách 2. Dùng công thức biến đổi $\ln$

Ta có:

$$\log_8 x + \log_4 y^2 = 5 \Leftrightarrow \frac{\ln x}{\ln 8} + \frac{2\ln y}{\ln 4} = 5, \tag{3}$$

$$\log_8 y + \log_4 x^2 = 7 \Leftrightarrow \frac{\ln y}{\ln 8} + \frac{2\ln x}{\ln 4} = 7. \tag{4}$$

Cộng theo vế và phân tích thành nhân tử của $(3)$ và $(4)$ ta có:

$$\left(\frac{1}{\ln 8} + \frac{2}{\ln 4}\right)(\ln x + \ln y) = 12$$

hay

$$\ln(xy) = \frac{12}{\frac{1}{\ln 8} + \frac{2}{\ln 4}} = \frac{12}{\frac{1}{3\ln 2} + \frac{2}{2\ln 2}} = \frac{12}{\frac{8}{6\ln 2}} = 9\ln 2 = \ln 2^9 \Leftrightarrow xy = 2^9 = 512.$$

Chọn **C**.

### Cách 3. Tương tự cách 1 và 2, sử dụng thêm công thức $\log_{a^n} b^n = \log_a b$

Ta có:

- $\log_8 x + \log_4 y^2 = 5 \Rightarrow \log_{2^3}\left(\sqrt[3]{x}\right)^3 + \log_{2^2} y^2 = 5 \Rightarrow \log_2 \sqrt[3]{x} + \log_2 y = 5 \Rightarrow \log_2\left(\sqrt[3]{x}\cdot y\right) = 5$ $(5)$.
- $\log_8 y + \log_4 x^2 = 7 \Rightarrow \log_{2^3}\left(\sqrt[3]{y}\right)^3 + \log_{2^2} x^2 = 7 \Rightarrow \log_2 \sqrt[3]{y} + \log_2 x = 7 \Rightarrow \log_2\left(\sqrt[3]{y}\cdot x\right) = 7$ $(6)$.

Cộng vế theo vế của $(5)$ và $(6)$ ta được:

$$\log_2\left(x^{\frac{4}{3}} y^{\frac{4}{3}}\right) = 12 \Rightarrow xy = 2^{12\cdot\frac{3}{4}} = 2^9 = 512.$$

### Cách 4. Đặt ẩn phụ đưa về hệ phương trình

Đặt $\log_8 x = a$, $\log_8 y = b$. Từ điều kiện đề bài ta có hệ phương trình:

$$\begin{cases} a + 3b = 5 \\ b + 3a = 7. \end{cases}$$

Cộng vế theo vế và đơn giản hệ phương trình ta được $a + b = 3$. Do đó:

$$\log_8(xy) = \log_8 x + \log_8 y = 3 \Rightarrow xy = 8^3 = 512.$$

### Cách 5. Cộng hai phương trình theo vế

Ta có:

$$\log_8 y + \log_8 x + \log_4 y^2 + \log_4 x^2 = 12 \Leftrightarrow \log_8(xy) + \log_4(x^2 y^2) = 12.$$

Đặt $\log_8(xy) = m$, $\log_4(x^2 y^2) = n$. Khi đó $xy = 8^m$, $(xy)^2 = 4^n \Rightarrow 8^{2m} = 4^n \Rightarrow 6m = 2n \Rightarrow n = 3m$. Kết hợp $m + n = 12$ suy ra $m = 3$, $n = 9$.

Do đó $\log_4(x^2 y^2) = 9 \Rightarrow (xy)^2 = (2^2)^9 \Rightarrow xy = 2^9 = 512$.

### Cách 6. Đưa về cùng cơ số $2$ sau khi cộng vế theo vế

Ta có:

$$\log_8(xy) + 2\log_4(xy) = 12 \Leftrightarrow \frac{\log_2(xy)}{\log_2 8} + \frac{2\log_2(xy)}{\log_2 4} = 12 \Leftrightarrow \frac{\log_2(xy)}{3} + \frac{2\log_2(xy)}{2} = 12$$

$$\Rightarrow \frac{4}{3}\log_2(xy) = 12 \Rightarrow \log_2(xy) = 9 \Rightarrow xy = 2^9 = 512.$$

### Cách 7. Dùng phương pháp mũ hóa lôgarit

Ta có:

- $\log_8 x + \log_4 y^2 = \log_2 x^{\frac{1}{3}} + \log_2 y = 5 \Rightarrow x^{\frac{1}{3}} y = 2^5$ $(7)$.
- $\log_8 y + \log_4 x^2 = \log_2 y^{\frac{1}{3}} + \log_2 x = 7 \Rightarrow y^{\frac{1}{3}} x = 2^7$ $(8)$.

Nhân vế theo vế của $(7)$ và $(8)$ ta được:

$$x^{\frac{4}{3}} y^{\frac{4}{3}} = 2^{12} \Rightarrow xy = 2^{12\cdot\frac{3}{4}} = 2^9 = 512.$$

### Cách 8. Đưa về một ẩn $\log_8(xy)$

Cộng hai phương trình ở điều kiện bài toán theo vế và biến đổi ta được:

$$\log_8(xy) + 2\log_4(xy) = 12.$$

Chú ý rằng $\log_4(xy) = \frac{3}{2}\log_8(xy)$. Đặt $a = \log_8(xy)$ thì ta được:

$$a + 3a = 12 \Rightarrow a = 3 \Rightarrow \log_8(xy) = 3 \Rightarrow xy = 8^3 = 512.$$

**Bùi Anh Trang** *(GV THCS Trần Văn Quang, Q. Tân Bình, TP. Hồ Chí Minh)*

*Nhận xét.* Ngoài $8$ cách giải của bạn Bùi Anh Trang, người đề xuất bài toán trên, Tòa soạn không nhận được thêm cách giải nào khác của các bạn gửi về.

*Người phụ trách:* **Lê Mai** *(Hà Nội)*

---

## Bài toán 86 *(Mời bạn đọc giải)*

*Mời các bạn gửi lời giải **Bài toán 86** dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.7.2024.*

**BÀI TOÁN 86.** Cho tam giác $ABC$ cân tại $A$ nội tiếp đường tròn $(O)$. $M$ là điểm trên cung $\widehat{AC}$ không chứa điểm $B$. $D$ là hình chiếu vuông góc của $A$ trên $MB$. Chứng minh rằng

$$MB - MC = 2MD.$$

**Nguyễn Đức Tấn** *(TP. Hồ Chí Minh)*
