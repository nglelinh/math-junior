---
layout: thtt_article
title: "Tiếng Anh qua các bài toán – Bài số 124 – Bài dịch số 122"
slug: "tieng-anh-qua-cac-bai-toan-124"
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Như Hoàng"
issue: 583
month: 1
year: 2026
magazine_pages: "43"
pages: "43"
lang: vi
permalink: /thtt/583/tieng-anh-qua-cac-bai-toan-124/
---

## Bài số 124

**Problem.** *A research student weighed lizard eggs in grams and recorded the results. The following box and whisker diagram shows a summary of the results where $$L$$ and $$U$$ are the lower and upper quartiles respectively.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art09-fig01.svg' | relative_url }}" alt="Biểu đồ hộp và ria (box and whisker diagram) Bài số 124">
</figure>

*The interquartile range is $$20$$ grams and there are no outliers in the results. Find the minimum possible value of $$U$$.*

**Solution.** Since there is no outlier, $$75 \le U + 1.5\,\text{IQR}$$, where $$\text{IQR} = U - L$$. Therefore, in this case, we have $$75 \le U + 1.5 \times 20 = U + 30$$. Hence $$45 \le U$$ and the minimum value for $$U$$ is $$45$$.

*Remark:* This problem is collected from an International Baccalaureate Math exam paper.

### Từ vựng / Kí hiệu

- **box and whisker diagram**: biểu đồ hộp và ria (một số SGK gọi là biểu đồ hộp)
- **lower quartile**: tứ phân vị thứ nhất $$Q_1$$
- **upper quartile**: tứ phân vị thứ ba $$Q_3$$
- **IQR (interquartile range)**: khoảng tứ phân vị

*Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

## Bài dịch số 122

**Bài toán.** *Xét tam giác Pascal:*

$$\begin{array}{ccccccccc}
 & & & & 1 & & & & \\
 & & & 1 & & 1 & & & \\
 & & 1 & & 2 & & 1 & & \\
 & 1 & & 3 & & 3 & & 1 & \\
1 & & 4 & & 6 & & 4 & & 1
\end{array}$$

*Nếu ta ghép các số trong mỗi hàng lại với nhau để tạo thành một số mới thì ta sẽ thu được số nào và tại sao?*

**Lời giải.** Nếu ta ghép các số trong mỗi hàng lại với nhau, ta sẽ thu được dãy số $$1, 11, 121, 1331, 14641, \ldots$$ Đây chính là dãy các lũy thừa của $$11$$: $$11^0, 11^1, 11^2, 11^3, 11^4, \ldots$$

Ta biết rằng tam giác Pascal bao gồm các hệ số trong khai triển nhị thức Newton. Chẳng hạn:

$$(10 + 1)^3 = 1 \cdot 10^3 + 3 \cdot 10^2 + 3 \cdot 10^1 + 1 = 1331.$$

Từ đó các số trong hàng thứ $$n$$ của tam giác Pascal tương ứng với các hệ số của $$10^i$$ trong khai triển của $$(10 + 1)^n$$, nên ta nhận được dãy các lũy thừa của $$11$$.

*Chú thích:* Bài toán do thầy Nghiêm Xuân Lực (Trường THPT Thăng Long, Hà Nội) đề xuất. Hoan nghênh các bạn Bùi Tùng Lâm (Hà Tĩnh) và Nguyễn Hùng Cường (Gia Lai) đã có bài dịch tốt.

*Như Hoàng (Hà Nội)*
