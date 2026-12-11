---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 32"
slug: "09-tieng-anh-qua-cac-bai-toan-bai-so-32"
section: "Tiếng Anh qua các bài toán"
author: "Ngô Việt Trung"
issue: 278
month: "08"
year: 2000
magazine_pages: "11"
pages: "11"
lang: vi
permalink: /thtt/278/09-tieng-anh-qua-cac-bai-toan-bai-so-32/
---

**Problem.** Show that, for all real values of $x$ (radians), $\cos(\sin x) > \sin(\cos x)$.

**Solution.** Because of periodicity, we need consider only values of $x$ belonging to some interval of length $2\pi$. Thus, assume that $-\pi/2 \le x < 3\pi/2$.

Suppose that $\pi/2 < x < 3\pi/2$. Then $-1 \le \cos x < 0$ so that $\sin(\cos x) < 0$, while $-\pi/2 < -1 \le \sin x \le 1 < \pi/2$ insures that $\cos(\sin x) \ge 0$. Hence $\cos(\sin x) > \sin(\cos x)$ for $\pi/2 < x < 3\pi/2$.

Consider the case that $-\pi/2 \le x \le \pi/2$. Clearly, the inequality holds for $x = 0$, while for $x < 0$, $\cos(\sin(-x)) = \cos(-\sin x) = \cos(\sin x)$ and $\sin(\cos(-x)) = \sin(\cos x)$. Therefore, it suffices to show the result for $0 < x \le \pi/2$. Now $0 < \sin x < x$ and since $\cos x$ is decreasing for $0 < x \le \pi/2$, $\cos(\sin x) > \cos x > \sin(\cos x)$.

## Từ mới

- **real** = thực (tính từ)
- **value** = giá trị
- **radian** = rađian
- **because of** = vì, do
- **periodicity** = tính tuần hoàn
- **interval** = khoảng, đoạn
- **length** = độ dài, chiều dài
- **assume** = giả sử, giả thiết (động từ)
- **insure** = bảo đảm (động từ)
- **hold** = đúng, xảy ra (động từ)
- **suffice** = đầy đủ, thỏa mãn (động từ)
- **decreasing** = giảm (tính từ)

> **Thủ khoa Đại học Bách khoa Pari:** *Ngô Đắc Tuấn* — Gương mặt trẻ Việt Nam tiêu biểu nhất trong năm 1996, Huy chương vàng Toán quốc tế hai năm liền (1995, 1996), Huy chương vàng thi toán châu Á – Thái Bình Dương (1996) — vừa nhận bằng tốt nghiệp của trường Đại học Bách khoa Pari (École Polytechnique) với vị trí thủ khoa (ngày 15.7.2000). Đây là lần đầu tiên một học sinh Việt Nam đạt được vinh dự này. Các danh thủ Olympic Toán quốc tế của Việt Nam: *Đỗ Quốc Anh*, *Nguyễn Thái Hà* cũng nhận bằng tốt nghiệp trường này cùng Ngô Đắc Tuấn. THTT xin chúc mừng thành tích của bạn. — *THTT*
