---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 17 & Bài dịch số 14"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-17
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lân · Hồ Hải"
issue: 476
month: "02"
year: 2017
magazine_pages: "38"
pages: "38"
lang: vi
permalink: /thtt/476/12-tieng-anh-qua-cac-bai-toan-bai-so-17/
---

## Bài số 17

*Nguyễn Phú Hoàng Lân (Trường ĐHKHTN, ĐHQG Hà Nội)*

**Problem.** Without calculator, compare two numbers $e^\pi$ and $\pi^e$.

**Solution.** Let $a = e^\pi$ and $b = \pi^e$. Taking natural logarithms preserves inequalities, therefore $a > b$ if and only if $\ln a > \ln b$ (1). Notice that (1) is equivalent to $\pi \ln e > e \ln \pi$, or:

$$\frac{\ln e}{e} > \frac{\ln \pi}{\pi}.$$

Consider the function $f(x) = \dfrac{\ln x}{x}$. We have $f'(x) = \dfrac{1 - \ln x}{x^2} < 0$ for $x > e$. Hence $f(x)$ is strictly decreasing for $x > e$. Since $\pi > e$, the inequality $\dfrac{\ln e}{e} > \dfrac{\ln \pi}{\pi}$ holds. Therefore, $e^\pi > \pi^e$.

### Từ vựng

- *calculator*: máy tính
- *compare*: so sánh
- *natural logarithms*: lôgarit tự nhiên
- *preserve*: giữ nguyên (chiều của bất phương trình)
- *inequality*: bất phương trình, bất đẳng thức

## Bài dịch số 14

*Hồ Hải (Hà Nội)*

**Bài toán.** Tìm số các số tự nhiên sao cho trong biểu diễn thập phân của mỗi số, các chữ số giảm dần từ trái qua phải.

*Lưu ý:* Lời giải sau do hai học sinh T. Hoang và C. Bac (Lớp 12, THPT chuyên KHTN, ĐHQG Hà Nội) đề xuất.

**Lời giải.** Xét dãy $10$ chữ số theo thứ tự giảm dần: `9 8 7 6 5 4 3 2 1 0`. Mỗi số tự nhiên có các chữ số giảm dần từ trái qua phải tương ứng $1$–$1$ với việc chọn ra ít nhất một vị trí trong $10$ vị trí này (gán chữ số `1` vào vị trí được chọn và `0` vào vị trí không chọn). Ví dụ: số $9410$ ứng với `1000010011`, số $3$ ứng với `0000001000`.

Vì loại trừ dãy toàn `0` (`0000000000`), có tất cả $2^{10} - 1 = 1023$ số thỏa mãn.

*(Ghi chú: Tòa soạn tuyên dương các bạn có bản dịch tốt và thông báo đặt mua Đóng tập Tạp chí TH&TT năm 2016 với giá bìa 199.000 đồng.)*
