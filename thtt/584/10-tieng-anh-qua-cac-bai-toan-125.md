---
layout: thtt_article
title: "Tiếng Anh qua các bài toán (Bài số 125 – Bài dịch số 123)"
issue: 584
order: 10
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Như Hoàng"
pages: "43"
permalink: /thtt/584/tieng-anh-qua-cac-bai-toan-125/
---

## Bài số 125

**Problem.** Find the number of arrangements of $$9$$ digits from $$1$$ to $$9$$ such that the digits $$1, 2,$$ and $$3$$ always appear in increasing order from left to right and not necessarily consecutively.

**Solution.** Let us consider two arrangements:

$$2\;1\;5\;6\;9\;8\;7\;4\;3 \qquad \text{and} \qquad 3\;1\;5\;6\;9\;8\;7\;4\;2.$$

To satisfy the requirement we need to permute the digits $$1, 2$$ and $$3$$ to get the arrangement

$$1\;2\;5\;6\;9\;8\;7\;4\;3.$$

Therefore the considered two arrangements (and all $$3!$$ permutations of $$1, 2, 3$$ in those positions) are counted as one. Thus the number of the arrangements is $$\dfrac{9!}{3!}$$.

### Từ vựng / Ký hiệu

- *arrangement*: cách sắp xếp
- *increasing*: tăng
- *consecutive*: liên tiếp

*Nguyễn Phú Hoàng Lan (University of Education, VNU, Hanoi)*

## Bài dịch số 123

**Bài toán.** Tìm số nghiệm tự nhiên của phương trình $$x + y + z = 12$$ với $$x \le 5$$.

**Lời giải.** Số nghiệm tự nhiên, không có bất kỳ ràng buộc nào, của phương trình $$x + y + z = 12$$ là $$C_{14}^2$$. Đây thực chất là bài toán chia kẹo của Euler, đã được nhắc đến trong một số trước.

Bây giờ ta quan tâm đến các nghiệm thỏa mãn điều kiện $$x \ge 6$$. Ta có thể lấy $$6$$ trong $$12$$ và gán nó cho $$x$$. Bằng cách này, bài toán được quy về việc đếm số nghiệm tự nhiên của phương trình $$x + y + z = 6$$, lại là bài toán chia kẹo của Euler với số nghiệm là $$C_8^2$$.

Do đó, số nghiệm tự nhiên của phương trình $$x + y + z = 12$$ với điều kiện $$x \le 5$$ bằng $$C_{14}^2 - C_8^2$$.

*Nhận xét.* Bài toán do thầy Nghiêm Xuân Lực (THPT Thăng Long, Hà Nội) đề xuất. Hoan nghênh các bạn Dương Trường Giang (Hưng Yên), Bùi Tùng Lâm (Hà Tĩnh) và Lê Bạch Hải Đăng (Cộng hòa Áo) đã có bài dịch tốt.

*Như Hoàng (Hà Nội)*
