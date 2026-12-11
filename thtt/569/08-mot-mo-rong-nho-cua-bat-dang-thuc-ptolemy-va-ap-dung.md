---
layout: thtt_article
title: "Một mở rộng nhỏ của bất đẳng thức Ptolemy và áp dụng"
slug: "08-mot-mo-rong-nho-cua-bat-dang-thuc-ptolemy-va-ap-dung"
section: "Bạn đọc tìm tòi"
author: "Hoàng Việt Dũng (GV THCS Đặng Thai Mai, Nghệ An), Nguyễn Công Lợi (GV THCS Thị trấn Quỳ Hợp, Nghệ An)"
issue: 569
month: 11
year: 2024
magazine_pages: "29–31"
lang: vi
permalink: /thtt/569/08-mot-mo-rong-nho-cua-bat-dang-thuc-ptolemy-va-ap-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/photos/sec-bandoctimtoi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Bất đẳng thức Ptolemy là một kết quả kinh điển của hình học sơ cấp. Khi chưa rõ thứ tự các đỉnh của tứ giác, dạng mở rộng cho bốn điểm bất kỳ giúp chứng minh nhiều bất đẳng thức hình học gọn gàng mà không phải chia trường hợp.

---

**Bài 1 (Mở rộng bất đẳng thức Ptolemy).** *Với bốn điểm $A, B, C, D$ bất kỳ trong mặt phẳng, chứng minh*
$$AB \cdot CD + AD \cdot BC \ge AC \cdot BD.$$

**Chứng minh.** Trên các tia $DA, DB, DC$ lần lượt lấy $M, N, P$ sao cho $DA \cdot DM = DB \cdot DN = DC \cdot DP = 1$.
Theo tam giác đồng dạng ($\triangle DMN \sim \triangle DBA$, ...), ta có:
$$\frac{MN}{AB} = \frac{DM}{DB} = \frac{DM \cdot DA}{DB \cdot DA} = \frac{1}{DA \cdot DB}; \qquad \frac{NP}{BC} = \frac{1}{DB \cdot DC}; \qquad \frac{MP}{AC} = \frac{1}{DA \cdot DC}.$$
Theo bất đẳng thức tam giác $MN + NP \ge MP$, thay các biểu thức trên rồi nhân hai vế với $DA \cdot DB \cdot DC$ thu được:
$$AB \cdot DC + BC \cdot DA \ge AC \cdot BD.$$

---

**Bài 2.** *Cho $\triangle ABC$ và điểm $E$ nằm trên cạnh $AC$. Chứng minh:*
a) $AE \cdot BC + EC \cdot AB \ge BE \cdot AC$.
b) $(BE - BA) \cdot AC \le (BC - AB) \cdot AE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b2.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 2">
  <figcaption>Hình vẽ Bài 2</figcaption>
</figure>

**Lời giải.**
a) Nếu $E$ trùng $A$ hoặc $C$, đẳng thức xảy ra. Nếu $E$ ở trong đoạn $AC$, dựng $\triangle MNP$ đồng dạng với $\triangle EAB$ theo tỉ số $k = EC$, tức $MP = AE \cdot EC$, $NP = EB \cdot EC$, $MN = AB \cdot EC$.
Trên tia đối của tia $PN$ lấy $K$ sao cho $\widehat{PKM} = \widehat{EBC}$, suy ra $\triangle PKM \sim \triangle EBC$ (g.g), từ đó $MK = BC \cdot AE$ và $PK = EC \cdot AE$ (do $MP = AE \cdot EC$).
Trong $\triangle MNK$: $MN + MK > NK = NP + PK$ cho $AB \cdot EC + BC \cdot AE > EB \cdot EC + AE \cdot EC$... *(Cụ thể theo tính tỉ lệ $NK = AC \cdot EB$, thu được $AB \cdot EC + BC \cdot AE > AC \cdot EB$; cũng có thể suy ra ngay từ Bài 1 cho bốn điểm $A, B, C, E$).*

b) *Hướng dẫn:* Bất đẳng thức này tương đương trực tiếp với câu a) vì $AC = AE + EC$.

---

**Bài 3.** *Cho $\triangle ABC$ và các điểm $D, E, F$ thỏa mãn $\widehat{DBC} = \widehat{ECA} = \widehat{FAB}$ và $\widehat{DCB} = \widehat{EAC} = \widehat{FBA}$. Chứng minh*
$$DB + DC + EA + EC + FA + FB \ge AD + BE + CF.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b3.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 3">
  <figcaption>Hình vẽ Bài 3</figcaption>
</figure>

**Lời giải.** Do $\triangle DBC \sim \triangle ECA \sim \triangle FAB$ (g.g), đặt $DB = x$, $DC = y$, $BC = z$; tồn tại $m, n > 0$ sao cho $EC = mx$, $EA = my$, $AC = mz$, $FA = nx$, $FB = ny$, $AB = nz$.
Áp dụng Bài 1 cho bốn điểm $A, B, C, D$:
$$AB \cdot DC + AC \cdot DB \ge AD \cdot BC \Rightarrow nz \cdot y + mz \cdot x \ge AD \cdot z \Rightarrow FB + EC \ge AD.$$
Tương tự có $BD + AE \ge CF$ và $FA + CD \ge BE$. Cộng ba bất đẳng thức theo vế ta được đpcm.

---

**Bài 4.** *Cho $\triangle ABC$ và $D \in BC$, $E \in AC$ sao cho $AD > BC$ và $\dfrac{AE}{EC} = \dfrac{BD}{AD - BC}$. Chứng minh $AD > BE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b4.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 4">
  <figcaption>Hình vẽ Bài 4</figcaption>
</figure>

**Lời giải.** Giả thiết cho $AE \cdot AD = BD \cdot EC + AE \cdot BC$ $(1)$.
Theo Bài 2: $AC \cdot BE < AB \cdot CE + BC \cdot AE$ $(2)$.
Giả sử phản chứng $AD \le BE$, khi đó kết hợp $(1)$ và $(2)$:
$$AC \cdot AD \le AC \cdot BE < AB \cdot EC + BC \cdot AE = AB \cdot EC + AE \cdot AD - EC \cdot BD$$
$$\Rightarrow EC(AD + BD - AB) < 0,$$
vô lí vì $AD + BD > AB$ trong $\triangle ABD$. Vậy $AD > BE$.

---

**Bài 5.** *Cho $\triangle ABC$ có $BC = a$, $AC = b$ cố định. Dựng ra ngoài tam giác hình vuông $ABDE$ tâm $O$. Gọi $M, N$ là trung điểm $BC, AC$. Tìm GTLN của $S = OM + ON$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b5.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 5">
  <figcaption>Hình vẽ Bài 5</figcaption>
</figure>

**Lời giải.** Gọi $K$ là trung điểm $AB$. Áp dụng Bài 1 cho bốn điểm $O, A, N, K$ (với $OA = \sqrt{2}\,OK$, $AK = OK$, $NK = \frac{a}{2}$, $AN = \frac{b}{2}$):
$$ON \cdot AK \le OA \cdot NK + OK \cdot AN \Rightarrow ON \le \frac{\sqrt{2}}{2}a + \frac{b}{2}.$$
Tương tự $OM \le \dfrac{\sqrt{2}}{2}b + \dfrac{a}{2}$. Cộng lại ta có:
$$S = OM + ON \le \frac{\sqrt{2} + 1}{2}(a + b).$$
Dấu bằng xảy ra khi $\widehat{KNA} + \widehat{KOA} = 180^\circ$ và $\widehat{KMB} + \widehat{KOB} = 180^\circ$, tức $\widehat{ACB} = 135^\circ$.

---

**Bài 6.** *Cho hình chữ nhật $ABCD$ và điểm $O$ bất kỳ. Tìm GTNN của $P = \dfrac{OA + OC}{OB + OD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b6.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 6">
  <figcaption>Hình vẽ Bài 6</figcaption>
</figure>

**Lời giải.** Áp dụng Bài 1 cho $(O, B, C, A)$ và $(O, A, C, D)$:
$$AC \cdot OB \le OA \cdot BC + OC \cdot AB \quad (1), \qquad AC \cdot OD \le OA \cdot CD + OC \cdot AD \quad (2).$$
Cộng $(1)$ và $(2)$ kết hợp $AB = CD$, $BC = AD$:
$$AC(OB + OD) \le (OA + OC)(AB + AD) \Leftrightarrow \frac{OA + OC}{OB + OD} \ge \frac{AC}{AB + AD}.$$
GTNN của $P$ là $\dfrac{AC}{AB + AD}$, đạt khi $O$ trùng với một đỉnh của hình chữ nhật $ABCD$.

---

**Bài 7.** *Chứng minh với bốn điểm $A, B, C, D$ bất kỳ ta luôn có $AB + BC + CA \ge 2AD\sin\widehat{BDC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b7.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 7">
  <figcaption>Hình vẽ Bài 7</figcaption>
</figure>

**Lời giải.** Gọi $O$ là tâm đường tròn ngoại tiếp $\triangle BCD$ (bán kính $OB = OC = OD$). Áp dụng Bài 1 cho $(O, A, B, C)$: $AB \cdot OC + AC \cdot OB \ge OA \cdot BC$.
Cộng hai vế với $BC \cdot OD$:
$$(AB + AC + BC) \cdot OB \ge (OA + OD) \cdot BC \ge AD \cdot BC = AD \cdot 2OB\sin\widehat{BDC}.$$
Chia hai vế cho $OB$ ta có đpcm.

---

**Bài 8.** *Cho $\triangle ABC$ có bán kính ngoại tiếp $R$ và các điểm $D \in BC$, $E \in CA$, $F \in AB$. Chứng minh*
$$\left(\frac{1}{AD} + \frac{1}{BE} + \frac{1}{CF}\right)(DE + EF + DF) \ge \frac{AB + BC + CA}{R}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b8.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 8">
  <figcaption>Hình vẽ Bài 8</figcaption>
</figure>

**Lời giải.** Áp dụng Bài 7 cho bốn điểm $A, D, E, F$:
$$\frac{DE + EF + DF}{AD} \ge \frac{2AD\sin\widehat{EAF}}{AD} = 2\sin A = \frac{BC}{R}.$$
Tương tự $\dfrac{DE + EF + DF}{BE} \ge \dfrac{AC}{R}$ và $\dfrac{DE + EF + DF}{CF} \ge \dfrac{AB}{R}$. Cộng ba bất đẳng thức theo vế ta được đpcm.

---

**Bài 9.** *Cho hình bình hành $ABCD$ và điểm $M$ bất kỳ. Chứng minh $MA \cdot MC + MB \cdot MD \ge AB \cdot AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b9.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 9">
  <figcaption>Hình vẽ Bài 9</figcaption>
</figure>

**Lời giải.** Dựng hình bình hành $ABNM$, khi đó $DMNC$ cũng là hình bình hành. Áp dụng Bài 1 cho bốn điểm $B, M, C, N$:
$$MC \cdot NB + MB \cdot CN \ge BC \cdot MN.$$
Vì $NB = MA$, $CN = MD$, $BC = AD$ và $MN = AB$, ta suy ra $MA \cdot MC + MB \cdot MD \ge AB \cdot AD$.

---

**Bài 10.** *Với bốn điểm $A, B, C, D$ bất kỳ, chứng minh*
$$DA \cdot DB \cdot AB + DB \cdot DC \cdot BC + DC \cdot DA \cdot AC \ge AB \cdot BC \cdot CA.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/569/figures/fig-08-b10.svg' | relative_url }}" alt="Hình vẽ minh họa Bài 10">
  <figcaption>Hình vẽ Bài 10</figcaption>
</figure>

**Lời giải.** Dựng hình bình hành $ABCM$. Theo Bài 9 (với hình bình hành $ABCM$ và điểm $D$):
$$DA \cdot DB + DC \cdot DM \ge CA \cdot CB \Rightarrow DA \cdot DB \cdot AB + DC \cdot DM \cdot AB \ge AB \cdot BC \cdot CA \quad (1).$$
Lại áp dụng Bài 1 cho $(D, B, M, A)$ (với $AM = BC$, $BM = AC$):
$$DB \cdot AM + AD \cdot BM \ge AB \cdot DM \Rightarrow DB \cdot BC + AD \cdot AC \ge AB \cdot DM$$
$$\Rightarrow DB \cdot DC \cdot BC + AD \cdot DC \cdot AC \ge AB \cdot DM \cdot CD \quad (2).$$
Kết hợp $(1)$ và $(2)$ suy ra $DA \cdot DB \cdot AB + DB \cdot DC \cdot BC + DC \cdot DA \cdot AC \ge AB \cdot BC \cdot CA$.

---

### Bài tập tự luyện

**Bài 1.** Cho hình vuông $ABCD$ và điểm $M$ thỏa mãn $MA + MB = a$ ($a > 0$ cho trước). Tìm GTLN của $P = MC + MD$.
*Hướng dẫn:* Dùng $MA \cdot BD + MB \cdot AD \ge MD \cdot AB$ và $MA \cdot BC + MB \cdot AC \ge MC \cdot AB$, suy ra $(AB + AC)(MA + MB) \ge (MC + MD)AB$.

**Bài 2.** Cho hai đường tròn đồng tâm $(O; r)$ và $(O; r_1)$ ($r < r_1$) và tứ giác $ABCD$ nội tiếp $(O; r)$. Các tia $AB, BC, CD, DA$ cắt $(O; r_1)$ tại $A_1, B_1, C_1, D_1$. Chứng minh
$$\frac{1}{r_1}(A_1B_1 + B_1C_1 + C_1D_1 + D_1A_1) \ge \frac{1}{r}(AB + BC + CD + DA).$$

**Bài 3.** Cho $\triangle ABC$ có độ dài các đường trung tuyến ứng với $A, B, C$ lần lượt là $m_a, m_b, m_c$. Chứng minh:
a) $a^2 m_a + b^2 m_b + c^2 m_c \le ab m_c + bc m_a + ca m_b$.
b) $m_a m_b + m_b m_c + m_c m_a \le 2p^2 - \dfrac{3}{4}(ab + bc + ca)$.

**Bài 4.** Cho $\triangle ABC$ có $AC$ là cạnh lớn nhất. Với mọi điểm $M$, chứng minh $MA + MC \ge MB$.

**Bài 5.** Cho $\triangle ABC$ có bán kính ngoại tiếp $R$ và $M, N, P$ là trung điểm các cạnh $BC, CA, AB$. Chứng minh
$$\frac{1}{AM} + \frac{1}{BN} + \frac{1}{CP} \ge \frac{2}{R}.$$
