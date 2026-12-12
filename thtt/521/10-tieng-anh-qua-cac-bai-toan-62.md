---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 62 & Bài dịch số 59"
slug: "10-tieng-anh-qua-cac-bai-toan-62"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 521
month: 11
year: 2020
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/521/10-tieng-anh-qua-cac-bai-toan-62/
---

### Bài số 62

*Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

**Problem.** Given the table

| $x$ | $1$ | $2$ | $3$ | $\dots$ | $n$ | $\dots$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Probability** | $p$ | $qp$ | $q^2p$ | $\dots$ | $q^{n-1}p$ | $\dots$ |

*(Lưu ý: bản in gốc ghi nhầm ô đầu tiên của hàng Probability và số hạng đầu của $S$ là $q$ thay vì $p$; lời giải dùng đúng $p$.)*

where $0 < p < 1$ and $q = 1 - p$. Compute the sum of infinitely many terms
$$S = p + qp + q^2p + \dots + q^{n-1}p + \dots$$

**Solution.** We have
$$S = p + qp + q^2p + \dots + q^n p + \dots = p(1 + q + q^2 + \dots + q^n + \dots) = p \cdot \frac{1}{1-q} = \frac{p}{p} = 1.$$

**Remark.** The above table is actually the distribution table for a random variable $x$ with geometric distribution with parameter $p$. The sum of all numbers in the second row is always equal to $1$ because it is the probability of all the possible outcomes.

#### Từ vựng

| Tiếng Anh | Nghĩa tiếng Việt |
| :--- | :--- |
| *distribution table* | bảng phân phối xác suất |
| *random variable* | biến ngẫu nhiên |
| *geometric distribution* | phân phối hình học |
| *parameter* | tham số |
| *possible outcomes* | các khả năng có thể xảy ra |

---

### Bài dịch số 59

*Hồ Hải (Hà Nội)*

**Bài toán.** Có $30$ chiếc kẹo giống hệt nhau. Hỏi có bao nhiêu cách phân phát kẹo cho $4$ đứa trẻ (có thể không phát hết tất cả số kẹo và một vài đứa trẻ có thể không nhận được chiếc kẹo nào)?

**Lời giải.** Thêm một người bạn nữa của bốn đứa trẻ để thành $5$ đứa trẻ. Việc phân phát $30$ chiếc kẹo (có thể không phát hết) cho $4$ đứa trẻ ban đầu tương đương với việc phân phát hết tất cả $30$ chiếc kẹo cho nhóm $5$ đứa trẻ. Bài toán quy về bài toán chia kẹo của Euler đã giới thiệu ở số báo trước: số cách phân phát thỏa mãn chính là số cách chọn $4$ vị trí (vách ngăn) trong $34$ vị trí ($30$ vị trí cho kẹo và $4$ vị trí cho vách ngăn). Kết quả là $C_{34}^4$.

*Nhận xét:* Tòa soạn tuyên dương các bạn đọc gửi bài dịch tốt và sớm đến từ Phú Thọ, Hải Phòng, Hưng Yên, Quảng Bình, Quảng Trị, Thừa Thiên Huế và Bà Rịa – Vũng Tàu.
