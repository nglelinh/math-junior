---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 38 & Bài dịch số 35"
slug: 10-tieng-anh-qua-cac-bai-toan-bai-so-38
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan & Hồ Hải"
issue: 497
month: "11"
year: 2018
magazine_pages: "33"
pages: [41]
lang: vi
permalink: /thtt/497/10-tieng-anh-qua-cac-bai-toan-bai-so-38/
---

## Bài số 38

**Problem.** *Find the mean, mode, median and standard deviation of:*

$$5, 2, 5, 1, 2, 1, 1, 1, 5, 3, 2, 3, 4, 5, 5.$$

*Hence write down, without working further, the mean, mode, median and standard deviation of:*

$$15, 12, 15, 11, 12, 11, 11, 11, 15, 13, 12, 13, 14, 15, 15.$$

**Solution.** We reorder the data first: $1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 5, 5, 5, 5, 5$.

Then the median is $3$. The mean $\bar{x} = 3$. The mode is $5$.
Applying the formula for the standard deviation we get $\text{sd}(x) \approx 1.63$.

The second data is obtained from the first one by adding $10$ to each number. Thus it is clear, without computing further, that the median is $13$, the mean $\bar{x} = 13$, the mode is $15$. And it is also not difficult to see that the two sets of data have the same standard deviation (why?).

**Remark.** The standard deviation is given by the formula

$$\text{sd}(x) = \sqrt{\frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \dots + (x_n - \bar{x})^2}{n}},$$

where $\bar{x}$ is the mean of the given data. This number tells us how data deviate from their mean.

### Từ vựng
- **Mean**: giá trị trung bình
- **Mode**: số xuất hiện nhiều lần
- **Median**: trung vị
- **Standard deviation**: độ lệch chuẩn

*(Translated by Nguyễn Phú Hoàng Lan — College of Science, Vietnam National University, Hanoi)*

## Bài dịch số 35

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/photos/header-bai-dich-35.webp' | relative_url }}" alt="Tiêu đề Bài dịch số 35">
</figure>

**Bài toán.** *Cho $\cos a = x$, trong đó $a$ là góc nhọn. Tìm $\tan a$ theo $x$.*

**Lời giải 1.** Ta có $\tan a = \dfrac{\sin a}{\cos a}$. Mà $\sin^2 a + \cos^2 a = 1$, hay $\sin^2 a = 1 - \cos^2 a$. Vì $a$ là góc nhọn nên $\sin a > 0$, từ đó $\sin a = \sqrt{1 - x^2}$. Vậy $\tan a = \dfrac{\sqrt{1 - x^2}}{x}$.

**Lời giải 2** *(Kỹ thuật giải tam giác)*. Ta vẽ một tam giác vuông có độ dài cạnh góc vuông kề với góc $a$ bằng $x$ và độ dài cạnh huyền bằng $1$. Theo định lý Pythagoras thì độ dài cạnh góc vuông đối diện với góc $a$ bằng $\sqrt{1 - x^2}$. Từ đó

$$\tan a = \frac{\text{cạnh đối}}{\text{cạnh kề}} = \frac{\sqrt{1 - x^2}}{x}. \quad \square$$

<figure class="thtt-fig">
<img src="{{ '/public/thtt/497/figures/hinh-20-baidich35.svg' | relative_url }}" alt="Tam giác vuông minh họa kỹ thuật giải tam giác trong Bài dịch số 35">
<figcaption>Tam giác vuông có cạnh huyền $1$, cạnh kề $x$, cạnh đối $\sqrt{1-x^2}$.</figcaption>
</figure>

**Lưu ý.**
- Các kỹ thuật trên rất hữu ích khi tính tích phân một số hàm số lượng giác.
- Kỹ thuật thứ hai thường rất rõ ràng và có thể áp dụng với các góc trong trường hợp tổng quát. Và ở đó ta cần phải chú ý về dấu.

*(Hồ Hải — Hà Nội)*
