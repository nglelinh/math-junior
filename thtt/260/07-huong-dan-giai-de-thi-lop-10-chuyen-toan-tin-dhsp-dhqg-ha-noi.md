---
layout: thtt_article
title: "Hướng dẫn giải đề thi vào lớp 10 chuyên toán-tin ĐHSP, ĐHQG Hà Nội"
slug: "07-huong-dan-giai-de-thi-lop-10-chuyen-toan-tin-dhsp-dhqg-ha-noi"
section: "Các kì thi toán"
author: "Tòa soạn THTT"
issue: 260
month: "02"
year: 1999
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/260/07-huong-dan-giai-de-thi-lop-10-chuyen-toan-tin-dhsp-dhqg-ha-noi/
---

> **Ghi chú số hóa:** Trong bản quét (scan) gốc của Tạp chí *Toán học và Tuổi trẻ* số 260, trang 14 gốc (chứa lời giải Câu 1 và phần đầu Câu 2) bị quét trùng thành trang 12 (*Đề ra kì này*). Dưới đây là toàn văn phần hướng dẫn giải in ở trang 15 (phần cuối Câu 2 và trọn vẹn Câu 3, Câu 4, Câu 5).

**Câu 2** *(phần cuối, tiếp theo trang 14).*

$$\Rightarrow a_2^2 + b_2^2 = 3 \cdot 5 \cdot 3 \cdot 7 + 4k \Rightarrow a_2^2 + b_2^2 \text{ chia } 4 \text{ dư } 3,\text{ vô lý.}$$

**Câu 3.** Điều kiện có nghĩa: $x > 0$. Chia $2$ vế cho $\sqrt{x(x^2 + 1)}$ và biến đổi để bất phương trình trở thành:
$$\sqrt{x + \frac{1}{x} - \frac{1}{x + \dfrac{1}{x}}} + \sqrt{1 - \frac{1}{x + \dfrac{1}{x}}} \le x + \frac{1}{x}.$$

Đặt $x + \dfrac{1}{x} = t \ge 2$, bất phương trình tương đương với:
$$\sqrt{1 - \frac{1}{t}} \le t - \sqrt{t - \frac{1}{t}}.$$

Hai vế dương $\forall t \ge 2$ nên bình phương ta được:
$$1 - \frac{1}{t} \le t^2 + t - \frac{1}{t} - 2t\sqrt{t - \frac{1}{t}}$$
$$\iff \frac{1}{t} \le t + 1 - 2\sqrt{t - \frac{1}{t}}$$
$$\iff 0 \le \left(\sqrt{t - \frac{1}{t}} - 1\right)^2$$
đúng $\forall t \ge 2$, bất phương trình đúng với mọi $x > 0$.

**Câu 4.** Gọi $O$ là trung điểm $AB = 2a$. Vẽ nửa đường tròn tâm $O$ bán kính $R = OC$ có đường kính $DE$ thuộc đường thẳng $AB$. $\angle ACB$ nhọn $\Rightarrow \angle ACB < \angle DCE \Rightarrow AB < DE \Rightarrow \triangle ABC$ nằm hoàn toàn trong tam giác vuông $DCE$. Ta sẽ chứng minh $S_{CDE} < \sqrt{3}$ là xong.

Thật vậy, $\angle BOC > \angle COA \Rightarrow \angle COB > 90^\circ$.

Gọi $CH$ là đường cao. Ta có:
$$OB^2 + OC^2 = OB^2 + OH^2 + CH^2 < CB^2 = AB^2 = 4a^2 \Rightarrow R^2 < 3a^2 \Rightarrow R < a\sqrt{3}.$$
$$S_{CDE} = R \cdot CH < CH \cdot a\sqrt{3} = \sqrt{3} \quad (\text{do } S_{ABC} = 1).$$

**Câu 5.** *Nhận xét:* Trong hình chữ nhật $ABCD$ nếu $N \in AB$ thì $ND + NC \le AD + AC$ (dễ chứng minh bằng cách lấy $D'$ đối xứng với $D$ qua trục $AB$).

1. Giả sử $M$ nằm trong hình chữ nhật $ABCD$. Qua $M$ kẻ $NP \perp AB$ ($N \in AB,\; P \in CD$). Áp dụng nhận xét trên ta có:
$$(MA + MD) + (MB + MC) \le NA + ND + NC + NB = AB + ND + NC \le AB + AD + AC.$$

2. Qua $M$ kẻ $HK \perp AD$ ($H \in AD,\; K \in BC$). Ta có:
$$MA \cdot MC \le MB \cdot MD \iff MA^2 \cdot MC^2 \le MB^2 \cdot MD^2$$
$$\iff (MN^2 + MH^2)(MK^2 + MP^2) \le (MN^2 + MK^2)(MH^2 + MP^2)$$
$$\iff (MN^2 - MP^2)(MH^2 - MK^2) \ge 0$$
$$\iff (MN - MP)(MH - MK) \ge 0.$$

Điều này xảy ra khi $M$ thuộc một trong hai hình chữ nhật $AEOS$ và $CROF$, trong đó $E, F, R, S, O$ lần lượt là trung điểm của $AB, BC, CD, DA, AC$.
