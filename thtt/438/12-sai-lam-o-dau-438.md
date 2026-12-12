---
layout: thtt_article
title: "Giải đáp bài «Đề bài và lời giải một bài toán» & Nghiệm ngoại lai xuất hiện do đâu?"
slug: "12-sai-lam-o-dau-438"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiền, Nguyễn Đắc Điệp"
issue: 438
month: "12"
year: 2013
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/438/12-sai-lam-o-dau-438/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

## Giải đáp bài «Đề bài và lời giải một bài toán» *(đăng trên TH&TT số 436, 10/2013)*

*Ngọc Hiền*

Trên tạp chí *Toán học và Tuổi trẻ* số 436 (10/2013) có nêu bài toán hình học giải tích phẳng yêu cầu tìm tọa độ đỉnh $A$ của tam giác $ABC$ biết $B(0; 1)$, $C(1; 0)$ và trực tâm $H(2; 1)$, cùng lời giải đi kèm.

Ta hãy kiểm tra trực tiếp sự tồn tại của tam giác $ABC$ thỏa mãn đề bài:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/438/figures/fig-12-tam-giac.svg' | relative_url }}" alt="Hình minh họa tam giác ABC và trực tâm H">
  <figcaption>Minh họa vị trí các điểm $B(0; 1)$, $C(1; 0)$ và $H(2; 1)$ trong mặt phẳng tọa độ</figcaption>
</figure>

- Đường thẳng $AH$ đi qua trực tâm $H(2; 1)$ và vuông góc với $BC$ nên nhận vectơ $\overrightarrow{BC} = (1; -1)$ làm vectơ pháp tuyến. Phương trình đường thẳng $AH$ là:
  $$1(x - 2) - 1(y - 1) = 0 \iff x - y - 1 = 0.$$
- Đường thẳng $AB$ đi qua $B(0; 1)$ và vuông góc với $CH$ nên nhận vectơ $\overrightarrow{CH} = (1; 1)$ làm vectơ pháp tuyến. Phương trình đường thẳng $AB$ là:
  $$1(x - 0) + 1(y - 1) = 0 \iff x + y - 1 = 0.$$

Tọa độ giao điểm $A$ của hai đường thẳng $AH$ và $AB$ là nghiệm của hệ:

$$\begin{cases} x - y - 1 = 0, \\ x + y - 1 = 0 \end{cases} \iff \begin{cases} x = 1, \\ y = 0. \end{cases}$$

Như vậy $A(1; 0) \equiv C$. Điều đó chứng tỏ **không tồn tại tam giác $ABC$** nào có $B(0; 1)$, $C(1; 0)$ và trực tâm $H(2; 1)$ — nói cách khác, **đề bài đã cho là sai**!

*(Các bạn có lời giải giải đáp đúng gửi về Tòa soạn đã được ghi nhận trong mục này.)*

## Nghiệm ngoại lai xuất hiện do đâu?

*Nguyễn Đắc Điệp (GV THPT Tứ Kỳ, Hải Dương)*

Trong một tài liệu tham khảo môn Toán có bài toán giải phương trình sau:

**Bài toán.** Giải phương trình

$$\sqrt{4x^2 + 5x + 1} - 2\sqrt{x^2 - x + 1} = 9x - 3. \tag{*}$$

**Lời giải trong tài liệu:**

Điều kiện xác định:

$$4x^2 + 5x + 1 \ge 0. \tag{1}$$

(Do $x^2 - x + 1 = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$ với mọi $x \in \mathbb{R}$.)

Đặt $a = \sqrt{4x^2 + 5x + 1}$ và $b = 2\sqrt{x^2 - x + 1}$ ($a \ge 0$, $b > 0$). Khi đó ta có:

$$a^2 - b^2 = (4x^2 + 5x + 1) - 4(x^2 - x + 1) = 9x - 3.$$

Mặt khác, từ phương trình $(*)$ ta lại có $a - b = 9x - 3$. Suy ra:

$$a^2 - b^2 = a - b \iff (a - b)(a + b - 1) = 0 \iff \left[\begin{aligned} &a = b, \\ &a + b = 1. \end{aligned}\right.$$

- **Trường hợp 1:** $a = b$. Khi đó $9x - 3 = 0 \iff x = \dfrac{1}{3}$ (thỏa mãn điều kiện $(1)$).
- **Trường hợp 2:** $a + b = 1 \implies b = 1 - a$. Thay vào $a - b = 9x - 3$ ta được:
  $$2a - 1 = 9x - 3 \iff 2a = 9x - 2 \iff 2\sqrt{4x^2 + 5x + 1} = 9x - 2.$$
  Phương trình này tương đương với:
  $$\begin{cases} 9x - 2 \ge 0, \\ 4(4x^2 + 5x + 1) = (9x - 2)^2 \end{cases} \iff \begin{cases} x \ge \dfrac{2}{9}, \\ 65x^2 - 56x = 0 \end{cases} \iff \begin{cases} x \ge \dfrac{2}{9}, \\ x = 0 \text{ hoặc } x = \dfrac{56}{65} \end{cases} \iff x = \dfrac{56}{65}.$$
  Giá trị $x = \dfrac{56}{65}$ thỏa mãn điều kiện $(1)$.

Vậy tài liệu kết luận tập nghiệm của phương trình là $T = \left\{\dfrac{1}{3};\, \dfrac{56}{65}\right\}$.

Tuy nhiên, khi thử trực tiếp $x = \dfrac{56}{65}$ vào phương trình ban đầu $(*)$, ta thấy giá trị này **không thỏa mãn** phương trình!

Đố các bạn: **Nghiệm ngoại lai $x = \dfrac{56}{65}$ đã xuất hiện ở bước biến đổi nào trong lời giải trên?**

*Mời các bạn gửi bài giải đáp về Tòa soạn.*
