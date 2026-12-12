---
layout: thtt_article
title: "Vận dụng tính chất các góc kề nhau liên tiếp để tính số đo góc"
slug: "02-van-dung-tinh-chat-cac-goc-ke-nhau-lien-tiep-de-tinh-so-do-goc"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình"
issue: 326
month: "08"
year: 2004
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/326/02-van-dung-tinh-chat-cac-goc-ke-nhau-lien-tiep-de-tinh-so-do-goc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

*(Hà Nội)*

Chúng ta bắt đầu từ một bài toán lớp 6:

### Bài toán 1

*Cho các góc $AOB, BOC, COD, DOE$ đôi một không có điểm trong chung, trong đó số đo của góc sau gấp đôi số đo của góc liền trước. Tính số đo của góc $AOB$ biết rằng $\widehat{AOE} = 150^\circ$.*

**Lời giải của một học sinh:** Đặt $\widehat{AOB} = x$ (Hình 1). Ta có:
$$\widehat{AOB} + \widehat{BOC} + \widehat{COD} + \widehat{DOE} = \widehat{AOE} \Rightarrow x + 2x + 4x + 8x = 150^\circ \Rightarrow 15x = 150^\circ \Rightarrow x = 10^\circ.$$
Vậy $\widehat{AOB} = 10^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/thcs-hinh-1-2.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Hai trường hợp của Bài toán 1">
  <figcaption>Hình 1 và Hình 2</figcaption>
</figure>

*Chú ý.* Lời giải trên chỉ đúng trong trường hợp các tia $OA, OB, OC, OD, OE$ đều nằm trong một nửa mặt phẳng có bờ chứa tia $OA$. Trong trường hợp các tia đó nằm trong cả hai nửa mặt phẳng có bờ chứa tia $OA$ (Hình 2) thì:
$$\widehat{AOB} + \widehat{BOC} + \widehat{COD} + \widehat{DOE} = 360^\circ - \widehat{AOE} \Rightarrow x + 2x + 4x + 8x = 360^\circ - 150^\circ \Rightarrow 15x = 210^\circ \Rightarrow x = 14^\circ.$$
Khi đó $\widehat{AOB} = 14^\circ$.

Như vậy khi giải phải xét hai trường hợp và bài toán 1 có hai nghiệm.

Có thể diễn đạt sự kiện trên một cách tổng quát bằng cách dùng khái niệm *các góc kề nhau liên tiếp*. Ta gọi các góc $A_1OA_2, A_2OA_3, A_3OA_4, \dots, A_{n-1}OA_n$ đôi một không có điểm trong chung (Hình 3) là *các góc kề nhau liên tiếp*. Cạnh $OA_1$ gọi là *cạnh đầu* và $OA_n$ gọi là *cạnh cuối*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Các góc kề nhau liên tiếp">
  <figcaption>Hình 3</figcaption>
</figure>

Vì các góc kề nhau liên tiếp không có điểm trong chung nên số đo các góc đều dương và tổng số đo của chúng không lớn hơn $360^\circ$. Xét ba trường hợp ở Hình 3 ta rút ra các góc kề nhau liên tiếp có tính chất sau:

**Tính chất.** Nếu các góc kề nhau liên tiếp:
1. Có góc tạo bởi cạnh đầu và cạnh cuối bằng $\alpha$ ($0^\circ \le \alpha \le 180^\circ$) thì tổng các góc đó hoặc bằng $\alpha$ khi $\alpha > 0^\circ$, hoặc bằng $360^\circ - \alpha$ khi $\alpha \ge 0^\circ$.
2. Có tổng các số đo bằng $\alpha$ ($0^\circ < \alpha \le 360^\circ$) thì góc tạo bởi cạnh đầu và cạnh cuối hoặc bằng $\alpha$ nếu $0^\circ < \alpha \le 180^\circ$, hoặc bằng $360^\circ - \alpha$ nếu $180^\circ < \alpha \le 360^\circ$.

Khi giải bài toán 1 ta đã sử dụng tính chất 1. Chúng ta cùng vận dụng tính chất trên để giải các bài toán sau:

### Bài toán 2

*Cho điểm $A$ nằm trong góc $xOy$ với $\widehat{xOy} = \alpha$. Gọi $B$ là điểm đối xứng với $A$ qua $Ox$, gọi $C$ là điểm đối xứng với $A$ qua $Oy$. Tính $\widehat{BOC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 2 với góc xOy nhọn/vuông và tù">
  <figcaption>Hình 4</figcaption>
</figure>

**Giải.** *(Hình 4)* Đặt $\widehat{BOx} = \widehat{xOA} = \widehat{O_1}$, $\widehat{AOy} = \widehat{yOC} = \widehat{O_2}$. Ta có:
$$\widehat{BOx} + \widehat{xOA} + \widehat{AOy} + \widehat{yOC} = 2(\widehat{O_1} + \widehat{O_2}) = 2\widehat{xOy} = 2\alpha.$$

Theo tính chất các góc kề nhau liên tiếp:
- Nếu $2\alpha \le 180^\circ$ hay $\alpha \le 90^\circ$ thì $\widehat{BOC} = 2\alpha$ (Hình 4a).
- Nếu $2\alpha \ge 180^\circ$ hay $\alpha > 90^\circ$ thì $\widehat{BOC} = 360^\circ - 2\alpha$ (Hình 4b).

*Chú ý:* Sẽ là thiếu sót nếu kết luận rằng $\widehat{BOC} = 2\alpha$. Cũng là không đúng nếu đặt $\widehat{AOB} = 2\widehat{O_1}$ và $\widehat{AOC} = 2\widehat{O_2}$ vì có thể $\widehat{O_1}$ hoặc $\widehat{O_2}$ lớn hơn $90^\circ$!

### Bài toán 3

*Cho góc tù $AOB$. Ở miền ngoài của góc đó, vẽ các tia $OC, OD$ sao cho $OC \perp OA$, $OD \perp OB$. Gọi $OM, ON$ là các tia phân giác của các góc $AOB, COD$. Chứng minh rằng:*
- *a) Các góc $AOB$ và $COD$ bù nhau.*
- *b) Các góc $MOB$ và $DON$ phụ nhau.*
- *c) $OM, ON$ là hai tia đối nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/thcs-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 3">
  <figcaption>Hình 5</figcaption>
</figure>

**Giải.** *(Hình 5)*

a) Giả sử $\widehat{AOB} = \alpha$ với $90^\circ < \alpha < 180^\circ$. Vì $\widehat{COA} + \widehat{AOB} + \widehat{BOD} = 90^\circ + \alpha + 90^\circ = 180^\circ + \alpha < 360^\circ$ nên các góc $COA, AOB, BOD$ là ba góc kề nhau liên tiếp (không có điểm trong chung). Theo tính chất nêu trên ta có $\widehat{COD} = 360^\circ - (180^\circ + \alpha) = 180^\circ - \alpha$ hay $\widehat{AOB} + \widehat{COD} = 180^\circ$. Vậy các góc $AOB$ và $COD$ bù nhau.

b) $\widehat{MOB} + \widehat{DON} = \dfrac{\widehat{AOB}}{2} + \dfrac{\widehat{COD}}{2} = \dfrac{\widehat{AOB} + \widehat{COD}}{2} = \dfrac{180^\circ}{2} = 90^\circ$. Vậy các góc $MOB$ và $DON$ phụ nhau.

c) $MOB, BOD, DON$ là các góc kề nhau liên tiếp:
$$\widehat{MOB} + \widehat{BOD} + \widehat{DON} = (\widehat{MOB} + \widehat{DON}) + \widehat{BOD} = 90^\circ + 90^\circ = 180^\circ.$$
Theo tính chất trên $\widehat{MON} = 180^\circ$. Vậy $OM, ON$ là hai tia đối nhau.

*Chú ý:*
1. Sẽ là không chuẩn xác nếu viết $\widehat{COA} + \widehat{AOB} + \widehat{BOD} + \widehat{DOC} = 360^\circ$ vì chưa chỉ ra hai góc $COA$ và $BOD$ không có điểm trong chung! (chẳng hạn ở đề bài cho $\widehat{AOC} = \widehat{BOD} = \beta$ mà $\alpha + 2\beta > 360^\circ$).
2. Sẽ là thiếu sót nếu viết $\widehat{MON} = \widehat{MOB} + \widehat{BOD} + \widehat{DON}$ bằng $180^\circ$, bởi vì trước khi kết luận rằng $\widehat{MON} = \widehat{MOB} + \widehat{BOD} + \widehat{DON}$, phải tính được $\widehat{MOB} + \widehat{BOD} + \widehat{DON}$ nhỏ hơn hoặc bằng $180^\circ$; nếu tổng này (bằng $\alpha$) lớn hơn $180^\circ$ thì $\widehat{MON} = 360^\circ - \alpha$.

Như vậy, tính chất của các góc kề nhau liên tiếp đã giúp ta giải nhiều bài toán về tính số đo góc một cách thuận lợi, không cần phải xét đến điều kiện lần lượt từng tia nằm giữa hai tia khác và không bỏ sót các trường hợp có thể xảy ra của bài toán.

### Các bài toán dành cho bạn đọc tự giải

- **Bài 1.** Cho các góc $AOB, BOC, COD$ đôi một không có điểm trong chung và đều có số đo bằng $\alpha$. Tính $\widehat{AOD}$.
  *Đáp số:* Nếu $\alpha \le 60^\circ$ thì $\widehat{AOD} = 3\alpha$, nếu $\alpha > 60^\circ$ thì $\widehat{AOD} = 360^\circ - 3\alpha$.
- **Bài 2.** Cho hai tia $Oy, Oz$ nằm trong hai nửa mặt phẳng đối nhau có bờ chứa tia $Ox$ với $\widehat{xOy} = a$, $\widehat{xOz} = b$. Tính $\widehat{yOz}$.
  *Đáp số:* Nếu $a + b \le 180^\circ$ thì $\widehat{yOz} = a + b$, nếu $a + b > 180^\circ$ thì $\widehat{yOz} = 360^\circ - (a + b)$.
- **Bài 3.** Cho hai tia $OB, OC$ nằm trong hai nửa mặt phẳng đối nhau có bờ chứa tia $OA$ và $\widehat{AOB} = a$, $\widehat{AOC} = b$, trong đó $a > b$. Tính $\widehat{AOD}$ biết rằng $OD$ là tia phân giác của góc $BOC$.
  *Đáp số:* $\widehat{AOD} = \dfrac{a - b}{2}$ nếu $a + b \le 180^\circ$; $\widehat{AOD} = 180^\circ - \dfrac{a - b}{2}$ nếu $a + b > 180^\circ$.
- **Bài 4.** Cho các góc $AOB, BOC, COD$ đôi một không có điểm trong chung, trong đó góc sau lớn hơn góc liền trước là $20^\circ$. Tính số đo của mỗi góc đó *(biết góc tạo bởi cạnh đầu và cạnh cuối bằng $132^\circ$)*.
  *Đáp số:* $24^\circ, 44^\circ, 64^\circ$ hoặc $56^\circ, 76^\circ, 96^\circ$.
