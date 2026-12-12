---
layout: thtt_article
title: "Hàm số lượng giác, hàm số mũ với dao động của âm thanh"
slug: "12-ham-so-luong-giac-ham-so-mu-voi-dao-dong-cua-am-thanh"
section: "Toán học với âm thanh"
author: "Nguyễn Đặng Trí Tín (Công ty CP Gia Định, NXBGD Việt Nam)"
issue: 430
month: "04"
year: 2013
magazine_pages: "28–29"
pages: "28–29"
lang: vi
permalink: /thtt/430/12-ham-so-luong-giac-ham-so-mu-voi-dao-dong-cua-am-thanh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/photos/header-toan-hoc-voi-am-thanh.webp' | relative_url }}" alt="Toán học với âm thanh">
</figure>

Âm thanh được tạo ra bởi sự dao động của một vật thể, lan truyền thành sóng âm đến tai người và làm rung màng nhĩ cùng tần số, từ đó hệ thần kinh tạo nên cảm giác về âm thanh.

## 1. So sánh âm thanh của tiếng Guitar và tiếng đóng cửa

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-12-wave-door-guitar.svg' | relative_url }}" alt="Đồ thị dao động âm thanh tiếng đóng cửa và tiếng đàn Guitar">
  <figcaption>So sánh đồ thị dao động của tiếng đóng cửa và tiếng đàn Guitar</figcaption>
</figure>

Cả hai âm thanh đều là dao động tắt dần, nhưng khác nhau ở tính đều đặn: tiếng đóng cửa có tần số hỗn tạp, giật cục (âm không có tính nhạc), trong khi tiếng đàn Guitar là dao động có tần số khá đều, nghe êm dịu (âm thanh **có tính nhạc**).

## 2. Biên độ, tần số và trường độ

Trong vật lí, âm thanh có ba thuộc tính cơ bản là **cường độ** (độ to nhỏ, ứng với *biên độ* $A$), **cao độ** (độ cao thấp, ứng với *tần số* $f$, đơn vị Hertz – Hz) và **âm sắc**. Xét dao động âm thanh có phương trình:

$$x = A\sin(2\pi ft)$$

với biến thời gian $t$, li độ $x$, biên độ $A$ và tần số không đổi $f$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-12-amplitude-freq.svg' | relative_url }}" alt="So sánh biên độ thấp/cao và tần số thấp/cao">
  <figcaption>Ảnh hưởng của biên độ $A$ và tần số $f$ lên hình dạng sóng âm</figcaption>
</figure>

- **Biên độ** càng lớn thì âm vang càng to; **tần số** càng cao (nhiều chu kì sóng trong 1 giây, ví dụ $1\text{ Hz}$ so với $10\text{ Hz}$) thì âm càng cao.
- Với âm thanh có tính nhạc còn có **trường độ** — khoảng thời gian tồn tại của sóng âm, tức độ dài một nốt nhạc tạo nên nhịp điệu.

## 3. Bí ẩn của các nốt nhạc

Trong âm nhạc có 7 nốt cơ bản *la, si, đô, rê, mi, fa, sol* tương ứng kí hiệu $A, B, C, D, E, F, G$. Khoảng cách giữa *mi–fa* và *si–đô* là nửa cung, còn các cặp kề khác là một cung, nên từ một nốt $A$ (*la*) tới nốt $A$ quãng tiếp theo có 12 nốt: $A, A\#, B, C, C\#, D, D\#, E, F, F\#, G, G\#$.

Nốt $A$ chuẩn ở giữa đàn piano có tần số $440\text{ Hz}$ (nốt $A$ ở quãng kế tiếp là $880\text{ Hz}$, tức gấp đôi tần số). Tần số 12 nốt trong một quãng tám **không** tăng tuyến tính theo $440 + \dfrac{440n}{12}$, mà tuân theo hàm số mũ:

$$y = 440 \times 2^{\frac{n}{12}} \quad \text{với } n = -21, -20, -19, \dots, 27.$$

Ứng với $n = 0$ là nốt $A$ ($440\text{ Hz}$).

## 4. Đồ thị tần số (Dùng MAPLE)

Vẽ đồ thị hàm $y = 440 \times 2^{\frac{n}{12}}$ trên đoạn $-21 \le n \le 27$ bằng phần mềm MAPLE cho thấy đường cong mũ tăng nhanh theo chỉ số nốt $n$:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/430/figures/fig-12-maple-freq.svg' | relative_url }}" alt="Đồ thị hàm số mũ tần số các nốt nhạc">
  <figcaption>Đồ thị hàm $y = 440 \times 2^{n/12}$ trên $[-21; 27]$</figcaption>
</figure>

## 5. Bảng tính tần số các nốt nhạc (Hz)

| Nốt | Quãng 1 | Quãng 2 | Quãng 3 | Quãng 4 |
| :---: | ---: | ---: | ---: | ---: |
| **C** | 130.82 | **261.63** | 523.25 | 1046.50 |
| **C#** | 138.59 | 277.18 | 554.37 | 1108.73 |
| **D** | 146.83 | 293.66 | 587.33 | 1174.66 |
| **D#** | 155.56 | 311.13 | 622.25 | 1244.51 |
| **E** | 164.81 | 329.63 | 659.26 | 1318.51 |
| **F** | 174.61 | 349.23 | 698.46 | 1396.91 |
| **F#** | 185.00 | 369.99 | 739.99 | 1479.98 |
| **G** | 196.00 | 392.00 | 783.99 | 1567.98 |
| **G#** | 207.65 | 415.30 | 830.61 | 1661.22 |
| **A** | 220.00 | **440.00** | 880.00 | 1760.00 |
| **A#** | 233.08 | 466.16 | 932.33 | 1864.66 |
| **B** | 246.94 | 493.88 | 987.77 | 1975.53 |
| **C (kế)** | — | — | — | 2093.00 |
