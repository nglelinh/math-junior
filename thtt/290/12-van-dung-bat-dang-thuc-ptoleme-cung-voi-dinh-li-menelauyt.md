---
layout: thtt_article
title: "Vận dụng bất đẳng thức Ptôlêmê cùng với định lí Mênêlauyt"
slug: "12-van-dung-bat-dang-thuc-ptoleme-cung-voi-dinh-li-menelauyt"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Trần Tuấn Anh (SV lớp Toán – Tin 2000 – ĐHKHTN – ĐHQG TP. Hồ Chí Minh)"
issue: 290
month: "08"
year: 2001
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/290/12-van-dung-bat-dang-thuc-ptoleme-cung-voi-dinh-li-menelauyt/
---

Xét $\triangle ABC$ có trung tuyến $AM$, phân giác $AD$. Lấy điểm $M'$ trên $BC$ sao cho $\widehat{BAM'} = \widehat{MAC}$ ($AM'$ là đường đối trung) (Hình 1). Khi đó ta có $\widehat{BAM} = \widehat{CAM'}$. Tương tự kẻ các đường đối trung $BN', CP'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/ptoleme-menelauyt-hinh1.svg' | relative_url }}" alt="Hình 1 — Đường đối trung AM', BN', CP' đồng quy tại điểm Lemoine G'">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có:

$$\frac{S_{BAM'}}{S_{CAM}} = \frac{\frac{1}{2}AB \cdot AM' \sin\widehat{BAM'}}{\frac{1}{2}AM \cdot AC \sin\widehat{MAC}} = \frac{AB \cdot AM'}{AM \cdot AC}, \qquad \frac{S_{BAM}}{S_{CAM'}} = \frac{AB \cdot AM}{AC \cdot AM'}.$$

Từ đó suy ra:

$$\frac{S_{BAM'}}{S_{CAM}} \cdot \frac{S_{BAM}}{S_{CAM'}} = \frac{AB^2}{AC^2} = \frac{c^2}{b^2}.$$

Thay $S_{BAM} = S_{CAM}$ và $\dfrac{S_{BAM'}}{S_{CAM'}} = \dfrac{BM'}{CM'}$ được $\dfrac{BM'}{CM'} = \dfrac{c^2}{b^2}$. Tương tự $\dfrac{CN'}{AN'} = \dfrac{a^2}{c^2}$, $\dfrac{AP'}{BP'} = \dfrac{b^2}{a^2}$ $(1)$.

Từ $(1)$ có $\dfrac{M'B}{M'C} \cdot \dfrac{N'C}{N'A} \cdot \dfrac{P'A}{P'B} = 1$. Theo định lí đảo Xêva thì $AM', BN', CP'$ đồng quy tại điểm đối trung $G'$.

Từ $\dfrac{BM'}{CM'} = \dfrac{c^2}{b^2}$ và $BM' + CM' = a$ ta được $BM' = \dfrac{ac^2}{b^2 + c^2}$, $CM' = \dfrac{ab^2}{b^2 + c^2}$. Tương tự:

$$AP' = \frac{cb^2}{a^2 + b^2},\quad AN' = \frac{bc^2}{a^2 + c^2},\quad BP' = \frac{ca^2}{a^2 + b^2},\quad CN' = \frac{ba^2}{a^2 + c^2} \qquad (2)$$

Từ $\dfrac{BM'}{MC} = \dfrac{S_{BAM'}}{S_{MAC}} = \dfrac{AB \cdot AM'}{AM \cdot AC} \Rightarrow \dfrac{AM'}{AM} = \dfrac{b}{c} \cdot \dfrac{ac^2}{b^2+c^2} \cdot \dfrac{2}{a} = \dfrac{2bc}{b^2 + c^2}$, suy ra:

$$AM' = \frac{2bc m_a}{b^2 + c^2}, \qquad BN' = \frac{2ac m_b}{a^2 + c^2}, \qquad CP' = \frac{2ab m_c}{a^2 + b^2} \qquad (3)$$

Áp dụng BĐT Ptôlêmê đối với tứ giác $BP'N'C$ ta có $CP' \cdot BN' \le BC \cdot P'N' + BP' \cdot CN'$ $(*)$. Từ $(*), (2), (3)$:

$$\frac{2ab m_c}{a^2 + b^2} \cdot \frac{2ac m_b}{a^2 + c^2} \le a \cdot P'N' + \frac{ca^2}{a^2 + b^2} \cdot \frac{ba^2}{a^2 + c^2} \Rightarrow P'N' \ge \frac{abc}{(a^2 + b^2)(a^2 + c^2)}(4m_b m_c - a^2) \qquad (4)$$

Áp dụng BĐT Ptôlêmê đối với tứ giác $AP'G'N'$ ta có:

$$P'N' \cdot G'A \le AP' \cdot G'N' + AN' \cdot P'G' \qquad (**)$$

Áp dụng định lí Mênêlauyt trong $\triangle AM'C$ với cát tuyến $BN'$ và $(1), (2)$ ta có:

$$\frac{G'A}{G'M'} \cdot \frac{BM'}{BC} \cdot \frac{N'C}{N'A} = 1 \Rightarrow \frac{G'A}{G'M'} = \frac{b^2 + c^2}{a^2} \Rightarrow G'A = \frac{b^2 + c^2}{a^2 + b^2 + c^2}AM' = \frac{2bc m_a}{a^2 + b^2 + c^2} \qquad (5)$$

Tương tự, xét $\triangle AP'C$ với cát tuyến $BN'$ và $\triangle BN'A$ với cát tuyến $CP'$ ta có:

$$P'G' = \frac{2ab c^2 m_c}{(a^2 + b^2)(a^2 + b^2 + c^2)} \qquad (6), \qquad N'G' = \frac{2ac b^2 m_b}{(a^2 + c^2)(a^2 + b^2 + c^2)} \qquad (7)$$

Thay $(2), (5), (6), (7)$ vào $(**)$ và rút gọn:

$$P'N' \le \frac{abc(b^2 m_b + c^2 m_c)}{m_a (a^2 + b^2)(a^2 + c^2)} \qquad (8)$$

Từ $(4), (8)$ có $b^2 m_b + c^2 m_c \ge m_a(4m_b m_c - a^2)$, tức là:

$$a^2 m_a + b^2 m_b + c^2 m_c \ge 4m_a m_b m_c \qquad (9)$$

Kết hợp với (B3) (xem THTT số 289, trang 5):

$$ab m_c + bc m_a + ca m_b \ge a^2 m_a + b^2 m_b + c^2 m_c \ge 4m_a m_b m_c \qquad \text{(C1)}$$

Ta cũng chứng minh được:

$$(a^2 + b^2 + c^2)(a m_a + b m_b + c m_c) \ge (a + b + c)(a^2 m_a + b^2 m_b + c^2 m_c) \qquad (10)$$

Thật vậy, $(10) \Leftrightarrow ab(a - b)(m_b - m_a) + bc(b - c)(m_c - m_b) + ac(a - c)(m_c - m_a) \ge 0$, đúng vì giả sử $a \ge b \ge c \Rightarrow m_a \le m_b \le m_c$. Từ $(9)$ và $(10)$ suy ra:

$$(a^2 + b^2 + c^2)(a m_a + b m_b + c m_c) \ge (a + b + c) \cdot 4m_a m_b m_c \qquad (11)$$

BĐT $(11)$ chính là điều cần chứng minh trong bài **T9/282** (THTT tháng 4/2001 của thầy Nguyễn Minh Hà): *Các trung tuyến $AM, BN, CP$ cắt đường tròn ngoại tiếp $\triangle ABC$ lần nữa tại $A', B', C'$. Chứng minh $A'B' + B'C' + C'A' \ge AB + BC + CA$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/ptoleme-menelauyt-hinh2.svg' | relative_url }}" alt="Hình 2 — Trung tuyến AM, BN, CP cắt đường tròn ngoại tiếp tại A', B', C'">
  <figcaption>Hình 2</figcaption>
</figure>

Thật vậy (Hình 2), từ $\triangle AGB \sim \triangle B'GA'$ suy ra $\dfrac{B'A'}{BA} = \dfrac{B'G}{AG}$. Tính được $AG = \dfrac{2}{3}m_a$, $B'G = \dfrac{1}{3}m_b + \dfrac{b^2}{4m_b} = \dfrac{a^2 + b^2 + c^2}{6m_b}$, do đó $B'A' = \dfrac{c(a^2 + b^2 + c^2)}{4m_a m_b}$. Cộng ba cạnh lại, bất đẳng thức $A'B' + B'C' + C'A' \ge a + b + c$ tương đương với $(11)$.

Áp dụng BĐT $(9)$ cho tam giác $PQC$ (có ba cạnh là $m_a, m_b, m_c$ và ba trung tuyến là $\frac{3}{4}a, \frac{3}{4}b, \frac{3}{4}c$) ta thu được:

$$a m_a^2 + b m_b^2 + c m_c^2 \ge \frac{9}{4}abc \Rightarrow 3(a^3 + b^3 + c^3) + 9abc \le 2(a + b + c)(a^2 + b^2 + c^2).$$

### Tóm lại

Trong tam giác có 3 cạnh $a, b, c$ và 3 trung tuyến $m_a, m_b, m_c$, ta có:

$$\text{(C1)} \quad ab m_c + bc m_a + ca m_b \ge a^2 m_a + b^2 m_b + c^2 m_c \ge 4m_a m_b m_c$$

$$\text{(C2)} \quad \frac{a^2 + b^2 + c^2}{a + b + c} \ge \frac{4m_a m_b m_c}{a m_a + b m_b + c m_c}$$

$$\text{(C3)} \quad 3(a^3 + b^3 + c^3) + 9abc \le 2(a + b + c)(a^2 + b^2 + c^2)$$

**Bài tập.** Chứng minh rằng trong tam giác có 3 góc nhọn với các cạnh $a, b, c$ có bất đẳng thức:

$$a^4(a - b)(a - c) + b^4(b - a)(b - c) + c^4(c - a)(c - b) \le a^2 b^2(a - b)^2 + b^2 c^2(b - c)^2 + c^2 a^2(c - a)^2.$$
