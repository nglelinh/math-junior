---
layout: thtt_article
title: "Toán học muôn màu — Sắp xếp 2007 đèn ba màu & Chuyển màu các đèn"
slug: "14-toan-hoc-muon-mau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 361
month: "07"
year: 2007
magazine_pages: "30, tiếp tr. 4"
pages: "30, 4"
lang: vi
permalink: /thtt/361/14-toan-hoc-muon-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/photos/banner-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Giải đáp bài: Sắp xếp 2007 đèn ba màu

*(Đề bài đăng trên THTT số 356 tháng 2.2007 do sơ suất đã in thiếu điều kiện ở giả thiết như dưới đây. Thành thật xin lỗi bạn đọc.)*

**Điều kiện:** Sau mỗi lần sắp xếp $2007$ đèn ba màu, nếu quay theo chiều kim đồng hồ $2007$ đèn quanh tâm một góc $\alpha$ nào đó với $0^\circ < \alpha < 36^\circ$ thì lại được sự sắp xếp như thế $(*)$.

**Lời giải.** Gọi $\alpha_0$ là góc nhỏ nhất thỏa mãn điều kiện $(*)$. Nếu $360^\circ = \alpha_0 \cdot t + \beta$ với $0^\circ < \alpha_0 < 36^\circ$, $t$ nguyên và $0^\circ < \beta < \alpha_0$, thì góc $\beta$ cũng thỏa mãn $(*)$, do đó $360^\circ = \alpha_0 \cdot t$. Gọi $n$ là số đèn nằm trong góc $\alpha_0$ thì $2007 = n \cdot t$ và trong $n$ đèn phải có cả ba màu. Vì $0^\circ < \alpha < 36^\circ$ nên $t > 10$, mà $2007 = 3^2 \cdot 223$, suy ra chỉ có thể $n = 3$ hoặc $n = 9$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/muon-mau-2007-den.svg' | relative_url }}" alt="Góc quay α0 và α trên vòng tròn 2007 đèn">
  <figcaption>Phân chia vòng tròn 2007 đèn theo góc quay cơ sở $\alpha_0$</figcaption>
</figure>

Ta chuyển việc xét số cách sắp xếp $2007$ đèn ba màu về việc xét số cách sắp xếp dãy $n$ đèn trong một góc $\alpha_0$ với ít nhất một đèn màu Tím ở đầu trái.

1) **Nếu có không quá ba đèn cùng màu liền nhau trong một góc $\alpha_0$** thì $n < 3 + 3 + 3 = 9$ nên chỉ có thể $n = 3$. Lúc đó chỉ có $2$ cách là *Tím, Lam, Đỏ* và *Tím, Đỏ, Lam*.

2) **Nếu có không quá bốn đèn cùng màu liền nhau trong một góc $\alpha_0$ và ít nhất một màu có hai đèn** thì $2 + 1 + 1 < n < 4 + 4 + 4$ nên chỉ có thể $n = 9$. Xảy ra ba trường hợp tương ứng với $1$ đèn Tím, $2$ đèn Tím và $3$ đèn Tím trong dãy $9$ đèn:

- **A. Với $1$ đèn Tím ở đầu trái của dãy $9$ đèn** thì còn $8$ vị trí cho đèn màu Lam và màu Đỏ:
  - *A1.* Với $4$ đèn màu Lam ($4$ vị trí còn lại màu Đỏ), có $2$ trường hợp $4$ đèn cùng màu liên tiếp. Vậy có $C_8^4 - 2 = 68$ cách.
  - *A2.* Với $3$ đèn màu Lam và $5$ đèn màu Đỏ có $41$ cách; tương tự với $3$ đèn màu Đỏ và $5$ đèn màu Lam có $41$ cách.
  - *A3.* Với $2$ đèn màu Lam và $6$ đèn màu Đỏ có $10$ cách; tương tự với $2$ đèn màu Đỏ và $6$ đèn màu Lam có $10$ cách.

- **B. Với $2$ đèn màu Tím** (trong đó $1$ đèn Tím ở đầu trái) còn $8$ vị trí cho $1$ đèn Tím và các đèn Lam, Đỏ:
  - *B1.* Với $3$ đèn Lam và $4$ đèn Đỏ có $20$ trường hợp $4$ đèn cùng màu liên tiếp. Vậy có $8 \cdot C_7^3 - 20 = 260$ cách.
  - *B2.* Với $2$ đèn Lam và $5$ đèn Đỏ có $120$ cách; tương tự với $2$ đèn Đỏ và $5$ đèn Lam có $120$ cách.

- **C. Với $3$ đèn màu Tím** (trong đó $1$ đèn Tím ở đầu trái) còn $8$ vị trí cho $2$ đèn Tím, $3$ đèn Lam và $3$ đèn Đỏ. Vậy có $C_8^2 \cdot C_6^3 = 560$ cách.

Như vậy tổng số cách sắp xếp $2007$ đèn ba màu trong trường hợp $n = 9$ là $1490$ cách.

## Bài mới: Chuyển màu các đèn

Trên một bảng có $25$ bóng đèn như ở hình 1, mỗi đèn có màu Đỏ hoặc màu Xanh. Một bảng điều khiển có các công tắc được ghi theo tọa độ đèn. Khi ấn công tắc của một đèn nào đấy thì đèn đó và tất cả các đèn tiếp xúc với đèn đó đều đổi màu. Chẳng hạn trên hình 1 nếu ấn công tắc D2 thì các đèn D2, D1, D3, E2, C2 đều đổi màu.

**Dành cho bạn đọc:**

1) Trên hình 1 có $8$ đèn xếp thành hình vuông màu Đỏ, các đèn còn lại màu Xanh. Hãy đặt một lệnh (một dãy sắp thứ tự sự ấn công tắc các đèn) để sau khi thực hiện lệnh đó thì tất cả các đèn đều có màu Đỏ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/muon-mau-chuyen-den-1.svg' | relative_url }}" alt="Hình 1 — Bảng 25 đèn với 8 đèn Đỏ xếp thành hình vuông">
  <figcaption>Hình 1</figcaption>
</figure>

2) Trên hình 2 có $5$ đèn xếp thành hình chữ T (viết tắt của Toán Tuổi trẻ) màu Đỏ, các đèn còn lại màu Xanh. Hãy đặt một lệnh để sau khi thực hiện lệnh đó thì tất cả các đèn đều có màu Đỏ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/muon-mau-chuyen-den-2.svg' | relative_url }}" alt="Hình 2 — Bảng 25 đèn với 5 đèn Đỏ xếp thành hình chữ T">
  <figcaption>Hình 2</figcaption>
</figure>

*Chú ý:* Lệnh càng ít lần ấn công tắc càng tốt.
