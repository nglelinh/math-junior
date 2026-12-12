---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 112 – Bài dịch số 110)"
slug: "tieng-anh-qua-cac-bai-toan-112"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 571
month: 1
year: 2025
magazine_pages: "42"
pages: "42"
lang: vi
permalink: /thtt/571/tieng-anh-qua-cac-bai-toan-112/
---

## BÀI SỐ 112

**PROBLEM.** *Compute the sum to infinity*
$$\sum_{n=0}^{\infty} \left(\frac{3}{4}\right)^n \cos(n\pi).$$

**Solution.** We have
$$\sum_{n=0}^{\infty} \left(\frac{3}{4}\right)^n \cos(n\pi) = 1 - \frac{3}{4} + \left(\frac{3}{4}\right)^2 - \left(\frac{3}{4}\right)^3 + \left(\frac{3}{4}\right)^4 + \dots$$

This is the sum to infinity of a geometric progression with the common ratio $r = -\dfrac{3}{4}$. Hence
$$\sum_{n=0}^{\infty} \left(\frac{3}{4}\right)^n \cos(n\pi) = \frac{1}{1 - \left(-\dfrac{3}{4}\right)} = \frac{4}{7}.$$

### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
|---|---|
| *sum to infinity* | tổng tới vô hạn (tổng của CSN lùi vô hạn) |
| *geometric progression* | cấp số nhân (CSN) |
| *common ratio* | công bội |

*— Nguyen Phu Hoang Lan (University of Education, VNU, Hanoi)*

## BÀI DỊCH SỐ 110

**BÀI TOÁN.** *Một thầy giáo có $12$ món quà, trong đó có $4$ món quà loại I và $8$ món quà loại II. Thầy giáo đặt quà vào $12$ cái hộp giống hệt nhau, sau đó gói lại theo cách giống hệt nhau. Thầy chọn ngẫu nhiên các hộp trong chúng rồi đưa cho $3$ em học sinh, mỗi em sẽ nhận được $4$ hộp quà. Tính xác suất để mỗi học sinh nhận được cả quà loại I và quà loại II.*

**Lời giải.** Số cách mà mỗi học sinh nhận được $4$ hộp quà là $C_{12}^4 \times C_8^4$.

Kí hiệu $3$ học sinh nhận quà là $A, B, C$. Có $3$ trường hợp thỏa mãn yêu cầu: ba học sinh nhận được số quà loại I lần lượt là $(1, 1, 2),\ (1, 2, 1)$ và $(2, 1, 1)$.
- Trường hợp $(1, 1, 2)$: số cách chọn là $(C_4^1 \times C_8^3) \times (C_3^1 \times C_5^3)$.
- Trường hợp $(1, 2, 1)$: số cách chọn là $(C_4^1 \times C_8^3) \times (C_3^2 \times C_5^2)$.
- Trường hợp $(2, 1, 1)$: số cách chọn là $(C_4^2 \times C_8^2) \times (C_2^1 \times C_6^3)$.

Do đó xác suất cần tìm là:
$$\frac{(C_4^1 \times C_8^3)(C_3^1 \times C_5^3) + (C_4^1 \times C_8^3)(C_3^2 \times C_5^2) + (C_4^2 \times C_8^2)(C_2^1 \times C_6^3)}{C_{12}^4 \times C_8^4} = \frac{32}{55}.$$

*Lưu ý:* Bài tập này được sưu tầm, chuyển thể và dịch từ đề thi mẫu HSA tháng 8 năm 2024 (Đại học Quốc gia Hà Nội, Việt Nam) và đã đăng trên TH&TT số 570, tháng 12 năm 2024; số này bổ sung thêm một cách giải khác.

*Nhận xét:* Rất tiếc kỳ này không có bạn nào gửi bài dịch về Tòa soạn. — **Hồ Hải (Hà Nội)**
