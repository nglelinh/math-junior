---
layout: thtt_article
title: "Một mở rộng nhỏ của bất đẳng thức Ptolemy và áp dụng"
slug: "mot-mo-rong-nho-cua-bat-dang-thuc-ptolemy-va-ap-dung"
section: "Bạn đọc tìm tòi"
author: "Hoàng Việt Dũng (GV THCS Đặng Thai Mai, Nghệ An) – Nguyễn Công Lợi (GV THCS Thị trấn Quỳ Hợp, Nghệ An)"
issue: 569
month: 11
year: 2024
magazine_pages: "29–31"
pages: "29–31"
lang: vi
permalink: /thtt/569/mot-mo-rong-nho-cua-bat-dang-thuc-ptolemy-va-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Bất đẳng thức Ptolemy là một kết quả kinh điển của hình học sơ cấp. Khi bỏ điều kiện tứ giác lồi (xét bốn điểm bất kỳ trong mặt phẳng), bất đẳng thức vẫn đúng và đặc biệt hữu hiệu trong những bài toán chưa biết thứ tự đỉnh.

**Bài 1 (Mở rộng bất đẳng thức Ptolemy).** *Chứng minh rằng với bốn điểm bất kỳ $A, B, C, D$ ta luôn có:*
$$AB\cdot CD + AD\cdot BC \ge AC\cdot BD.$$

*Chứng minh.* Trên các tia $DA, DB, DC$ lần lượt lấy các điểm $M, N, P$ sao cho $DA\cdot DM = DB\cdot DN = DC\cdot DP = 1$.
Khi đó $\triangle DMN \sim \triangle DBA$ nên:
$$\frac{MN}{AB} = \frac{DM}{DB} = \frac{DM\cdot DA}{DB\cdot DA} = \frac{1}{DA\cdot DB}.$$
Tương tự: $\dfrac{NP}{BC} = \dfrac{1}{DB\cdot DC}$ và $\dfrac{MP}{AC} = \dfrac{1}{DA\cdot DC}$.
Theo bất đẳng thức tam giác $MN + NP \ge MP$, thay các độ dài vào và quy đồng ta thu được $AB\cdot DC + BC\cdot DA \ge AC\cdot BD$.

**Bài 2.** *Cho tam giác $ABC$ và điểm $E$ thuộc cạnh $AC$. Chứng minh:*
a) $AE\cdot BC + EC\cdot AB \ge BE\cdot AC$.
b) $(BE - BA)\cdot AC \le (BC - AB)\cdot AE$.

*Lời giải.*
a) Nếu $E \equiv A$ hoặc $E \equiv C$ thì dấu bằng xảy ra. Với $E$ nằm giữa $A, C$, dựng $\triangle PMN \sim \triangle EAB$ theo tỉ số $k = EC$, tức $MP = AE\cdot EC,\ NP = EB\cdot EC,\ MN = AB\cdot EC$. Trên tia đối của tia $PN$ lấy $K$ sao cho $\widehat{PKM} = \widehat{EBC} \Rightarrow \triangle PKM \sim \triangle EBC$, suy ra $MK = BC\cdot AE$. Trong $\triangle MNK$ có $MN + MK > NK$, dẫn tới $AB\cdot EC + BC\cdot AE > AC\cdot EB$. *(Cũng có thể suy trực tiếp từ Bài 1 cho bốn điểm $A, B, C, E$.)*
b) Biến đổi tương đương về câu a).

**Bài 3.** *Cho tam giác $ABC$ và các điểm $D, E, F$ sao cho $\widehat{DBC} = \widehat{ECA} = \widehat{FAB}$ và $\widehat{DCB} = \widehat{EAC} = \widehat{FBA}$. Chứng minh:*
$$DB + DC + EA + EC + FA + FB \ge AD + BE + CF.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-bai2-3.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 2 và Bài 3">
  <figcaption>Hình vẽ Bài 2 (trái) và Bài 3 (phải).</figcaption>
</figure>

*Lời giải.* Do $\triangle DBC \sim \triangle ECA \sim \triangle FAB$ (g.g), đặt $DB = x,\ DC = y,\ BC = z$, tồn tại $m, n > 0$ sao cho $EC = mx,\ EA = my,\ AC = mz$ và $FA = nx,\ FB = ny,\ AB = nz$.
Áp dụng Bài 1 cho bốn điểm $A, B, C, D$:
$$AB\cdot DC + AC\cdot DB \ge AD\cdot BC \Rightarrow nz\cdot y + mz\cdot x \ge AD\cdot z \Rightarrow FB + EC \ge AD.$$
Tương tự: $BD + AE \ge CF$ và $FA + CD \ge BE$. Cộng ba bất đẳng thức lại thu được điều phải chứng minh.

**Bài 4.** *Cho $\triangle ABC$ và $D \in BC,\ E \in AC$ sao cho $AD > BC$ và $\dfrac{AE}{EC} = \dfrac{BD}{AD - BC}$. Chứng minh $AD > BE$.*

*Lời giải.* Từ giả thiết suy ra $AE\cdot AD = BD\cdot EC + AE\cdot BC$ $(1)$.
Theo Bài 2: $AC\cdot BE < AB\cdot CE + BC\cdot AE$ $(2)$.
Giả sử phản chứng $AD \le BE$, khi đó:
$$AC\cdot AD \le AC\cdot BE < AB\cdot EC + BC\cdot AE = AB\cdot EC + AE\cdot AD - EC\cdot BD \Rightarrow EC(AD + BD - AB) < 0,$$
vô lí vì $AD + BD > AB$. Vậy $AD > BE$.

**Bài 5.** *Cho $\triangle ABC$ có $BC = a,\ AC = b$ không đổi. Dựng ra ngoài hình vuông $ABDE$ tâm $O$. Gọi $M, N$ là trung điểm $BC, AC$. Tìm GTLN của $S = OM + ON$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-bai4-5.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 4 và Bài 5">
  <figcaption>Hình vẽ Bài 4 (trái) và Bài 5 (phải).</figcaption>
</figure>

*Lời giải.* Gọi $K$ là trung điểm $AB$. Áp dụng Bài 1 cho bốn điểm $O, A, N, K$ với $OA = \sqrt{2}\,AK,\ OK = AK,\ NK = \dfrac{a}{2},\ AN = \dfrac{b}{2}$:
$$ON\cdot AK \le OA\cdot NK + OK\cdot AN \Rightarrow ON \le \frac{\sqrt{2}}{2}a + \frac{b}{2}.$$
Tương tự: $OM \le \dfrac{\sqrt{2}}{2}b + \dfrac{a}{2}$. Cộng lại ta được $S \le \dfrac{\sqrt{2} + 1}{2}(a + b)$.
Dấu bằng xảy ra khi $\widehat{KNA} + \widehat{KOA} = 180^\circ$ và $\widehat{KMB} + \widehat{KOB} = 180^\circ$, tức $\widehat{ACB} = 135^\circ$.

**Bài 6.** *Cho hình chữ nhật $ABCD$ và điểm $O$ bất kỳ. Tìm GTNN của $P = \dfrac{OA + OC}{OB + OD}$.*

*Lời giải.* Áp dụng Bài 1 cho $(O, B, C, A)$ và $(O, A, C, D)$:
$$AC\cdot OB \le OA\cdot BC + OC\cdot AB, \qquad AC\cdot OD \le OA\cdot CD + OC\cdot AD.$$
Vì $AB = CD$ và $BC = AD$, cộng hai bất đẳng thức thu được:
$$AC(OB + OD) \le (OA + OC)(AB + AD) \Leftrightarrow \frac{OA + OC}{OB + OD} \ge \frac{AC}{AB + AD}.$$
GTNN của $P$ bằng $\dfrac{AC}{AB + AD}$, đạt khi $O$ trùng một đỉnh của hình chữ nhật.

**Bài 7.** *Chứng minh rằng với bốn điểm bất kỳ $A, B, C, D$ ta có $AB + BC + CA \ge 2AD\sin\widehat{BDC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-bai6-7.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 6 và Bài 7">
  <figcaption>Hình vẽ Bài 6 (trái) và Bài 7 (phải).</figcaption>
</figure>

*Lời giải.* Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle BCD$ (bán kính $OB = OC = OD$). Áp dụng Bài 1 cho $(O, A, B, C)$:
$$AB\cdot OC + AC\cdot OB \ge OA\cdot BC.$$
Cộng hai vế với $BC\cdot OD$:
$$(AB + AC + BC)\cdot OB \ge (AO + OD)\cdot BC \ge AD\cdot BC = AD\cdot 2OB\sin\widehat{BDC}.$$
Chia hai vế cho $OB > 0$ thu được điều phải chứng minh.

**Bài 8.** *Cho $\triangle ABC$ có bán kính đường tròn ngoại tiếp $R$. Các điểm $D, E, F$ lần lượt thuộc $BC, CA, AB$. Chứng minh:*
$$\left(\frac{1}{AD} + \frac{1}{BE} + \frac{1}{CF}\right)(DE + EF + DF) \ge \frac{AB + BC + CA}{R}.$$

*Lời giải.* Theo Bài 7 cho bốn điểm $A, D, E, F$:
$$\frac{DE + EF + DF}{AD} \ge \frac{2AD\sin\widehat{EAF}}{AD} = 2\sin A = \frac{BC}{R}.$$
Tương tự: $\dfrac{DE + EF + DF}{BE} \ge \dfrac{AC}{R}$ và $\dfrac{DE + EF + DF}{CF} \ge \dfrac{AB}{R}$. Cộng theo vế ba bất đẳng thức có ngay đpcm.

**Bài 9.** *Cho hình bình hành $ABCD$ và điểm $M$ bất kỳ. Chứng minh $MA\cdot MC + MB\cdot MD \ge AB\cdot AD$.*

*Lời giải.* Dựng hình bình hành $ABNM$, khi đó $DMNC$ cũng là hình bình hành nên $NB = MA,\ NC = MD$. Áp dụng Bài 1 cho bốn điểm $B, M, C, N$:
$$MC\cdot NB + MB\cdot CN \ge BC\cdot MN \Rightarrow MA\cdot MC + MB\cdot MD \ge AB\cdot AD.$$

**Bài 10.** *Chứng minh rằng với bốn điểm $A, B, C, D$ bất kỳ:*
$$DA\cdot DB\cdot AB + DB\cdot DC\cdot BC + DC\cdot DA\cdot AC \ge AB\cdot BC\cdot CA.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-bai8-9-10.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 8, Bài 9 và Bài 10">
  <figcaption>Hình vẽ Bài 8 (trái), Bài 9 (giữa) và Bài 10 (phải).</figcaption>
</figure>

*Lời giải.* Dựng hình bình hành $ABCM$. Theo Bài 9 (với hình bình hành $ABCM$ và điểm $D$):
$$DA\cdot DB + DC\cdot DM \ge CA\cdot CB \Rightarrow DA\cdot DB\cdot AB + DC\cdot DM\cdot AB \ge AB\cdot BC\cdot CA \quad (1).$$
Theo Bài 1 cho bốn điểm $A, B, D, M$ (chú ý $AM = BC,\ BM = AC$):
$$DB\cdot AM + AD\cdot BM \ge AB\cdot DM \Rightarrow DB\cdot DC\cdot BC + AD\cdot DC\cdot AC \ge AB\cdot DM\cdot CD \quad (2).$$
Cộng $(1)$ và $(2)$ (rút gọn $AB\cdot DM\cdot DC$) thu được điều phải chứng minh.

## Bài tập tự luyện

**Bài 1.** Cho hình vuông $ABCD$ và điểm $M$ sao cho $MA + MB = a$ ($a > 0$ cho trước). Tìm GTLN của $P = MC + MD$.
*HD:* Từ $MA\cdot BD + MB\cdot AD \ge MD\cdot AB$ và $MA\cdot BC + MB\cdot AC \ge MC\cdot AB$ suy ra $(AB + AC)(MA + MB) \ge (MC + MD)AB$.

**Bài 2.** Cho hai đường tròn đồng tâm $(O; r),\ (O; r_1)$ ($r < r_1$) và tứ giác $ABCD$ nội tiếp $(O; r)$. Các tia $AB, BC, CD, DA$ cắt $(O; r_1)$ lần lượt tại $A_1, B_1, C_1, D_1$. Chứng minh:
$$\frac{1}{r_1}(A_1B_1 + B_1C_1 + C_1D_1 + D_1A_1) \ge \frac{1}{r}(AB + BC + CD + DA).$$

**Bài 3.** Cho $\triangle ABC$ có độ dài các trung tuyến kẻ từ $A, B, C$ lần lượt là $m_a, m_b, m_c$. Chứng minh:
a) $a^2 m_a + b^2 m_b + c^2 m_c \le ab m_c + bc m_a + ca m_b$.
b) $m_a m_b + m_b m_c + m_c m_a \le 2p^2 - \dfrac{3}{4}(ab + bc + ca)$.

**Bài 4.** Cho $\triangle ABC$ có $AC$ là cạnh lớn nhất. Với điểm $M$ bất kỳ, chứng minh $MA + MC \ge MB$.

**Bài 5.** Cho $\triangle ABC$ bán kính ngoại tiếp $R$; $M, N, P$ là trung điểm $BC, CA, AB$. Chứng minh:
$$\frac{1}{AM} + \frac{1}{BN} + \frac{1}{CP} \ge \frac{2}{R}.$$
